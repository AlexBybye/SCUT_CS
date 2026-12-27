"""Build version-bound SQLite vector files for an immutable corpus candidate."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import shutil
import sqlite3
import struct
import sys
from contextlib import closing
from collections import defaultdict
from pathlib import Path
from tempfile import mkdtemp
from typing import Iterable

from .adapters.onnx import OnnxEmbeddingProvider
from .embedding import EmbeddingProvider
from .vector_store import VectorStore


def build_candidate_vectors(
    candidate_path: Path,
    embedding: EmbeddingProvider,
    *,
    batch_size: int = 32,
    reuse_candidate: Path | None = None,
    embedding_fingerprint: str | None = None,
) -> int:
    """Atomically publish one vector SQLite file per inactive candidate course."""
    if isinstance(batch_size, bool) or batch_size < 1:
        raise ValueError("vector batch_size must be positive")
    candidate = candidate_path.resolve()
    metadata = json.loads((candidate / "metadata.json").read_text(encoding="utf-8"))
    if metadata.get("embedding_model_id") != embedding.model_id:
        raise ValueError("candidate embedding_model_id does not match provider")
    active_path = candidate.parent.parent / "active.json"
    if active_path.is_file():
        active = json.loads(active_path.read_text(encoding="utf-8"))
        if active.get("active_corpus_version") == metadata.get("corpus_version"):
            raise ValueError("cannot build vectors for the active corpus candidate")
    total = 0
    by_course: dict[str, list[dict[str, object]]] = defaultdict(list)
    for course_file in sorted((candidate / "courses").glob("*.json")):
        course = json.loads(course_file.read_text(encoding="utf-8"))
        course_id = course.get("course_id")
        chunks = course.get("chunks")
        if not isinstance(course_id, str) or not isinstance(chunks, list):
            raise ValueError(f"invalid course payload: {course_file.name}")
        by_course[course_id].extend(chunk for chunk in chunks if isinstance(chunk, dict))
    staging = Path(mkdtemp(prefix=".vectors-", dir=candidate))
    try:
        for course_id, chunks in by_course.items():
            # Similar input lengths share a batch, reducing ONNX padding cost.
            # IDs and input hashes remain tied to each original chunk.
            chunks.sort(key=lambda chunk: len(_chunk_text(chunk)))
            print(f"building vectors: {course_id} ({len(chunks)} chunks)", file=sys.stderr, flush=True)
            vector_path = staging / f"{course_id}.db"
            store = VectorStore(
                vector_path, dimensions=embedding.dimensions, model_id=embedding.model_id
            )
            try:
                old_rows: dict[str, tuple[str, bytes]] = {}
                prior_path = (reuse_candidate.resolve() / "vectors" / f"{course_id}.db") if reuse_candidate else None
                if embedding_fingerprint and prior_path is not None and prior_path.is_file():
                    try:
                        prior = sqlite3.connect(prior_path.as_uri() + "?mode=ro", uri=True)
                        try:
                            meta = dict(prior.execute("SELECT key, value FROM meta"))
                            if (meta.get("model_id") == embedding.model_id
                                    and meta.get("dimensions") == str(embedding.dimensions)
                                    and meta.get("embedding_fingerprint") == embedding_fingerprint):
                                old_rows = {cid: (input_hash, blob) for cid, input_hash, blob in prior.execute(
                                    "SELECT v.chunk_id, h.input_sha256, v.vector FROM vectors v JOIN input_hashes h ON h.chunk_id=v.chunk_id WHERE v.course_id=?", (course_id,))}
                        finally:
                            prior.close()
                    except sqlite3.Error:
                        old_rows = {}  # Legacy or unverifiable stores always rebuild.
                hashes = {}
                for offset in range(0, len(chunks), batch_size):
                    batch = chunks[offset : offset + batch_size]
                    texts = [_chunk_text(chunk) for chunk in batch]
                    pending, records = [], []
                    for chunk, input_text in zip(batch, texts):
                        cid = str(chunk["chunk_id"])
                        input_hash = hashlib.sha256(input_text.encode("utf-8")).hexdigest()
                        hashes[cid] = input_hash
                        old = old_rows.get(cid)
                        vector = None
                        if (old and old[0] == input_hash and isinstance(old[1], bytes)
                                and len(old[1]) == embedding.dimensions * 4):
                            unpacked = struct.unpack(f"{embedding.dimensions}f", old[1])
                            if all(math.isfinite(value) for value in unpacked):
                                vector = unpacked
                        if vector is None:
                            pending.append((cid, input_text))
                        else:
                            records.append((cid, course_id, vector))
                    vectors = embedding.embed([text for _, text in pending]) if pending else []
                    if len(vectors) != len(pending):
                        raise ValueError("embedding provider returned an unexpected batch size")
                    records.extend((cid, course_id, vector) for (cid, _), vector in zip(pending, vectors))
                    store.bulk_upsert(records)
                    total += len(batch)
            finally:
                store.close()
            if embedding_fingerprint:
                with closing(sqlite3.connect(vector_path)) as connection:
                    connection.execute("CREATE TABLE input_hashes (chunk_id TEXT PRIMARY KEY, input_sha256 TEXT NOT NULL)")
                    connection.executemany("INSERT INTO input_hashes VALUES (?, ?)", hashes.items())
                    connection.execute("INSERT INTO meta (key,value) VALUES ('embedding_fingerprint',?)", (embedding_fingerprint,))
                    connection.commit()
        vectors_root = candidate / "vectors"
        vectors_root.mkdir(parents=True, exist_ok=True)
        for vector_path in staging.glob("*.db"):
            os.replace(vector_path, vectors_root / vector_path.name)
        for stale in vectors_root.glob("*.db"):
            if stale.stem not in by_course:
                stale.unlink()
    finally:
        shutil.rmtree(staging, ignore_errors=True)
    return total


def _chunk_text(chunk: dict[str, object]) -> str:
    parts: list[str] = []
    for key in ("source_title", "heading_path", "question_id", "text"):
        value = chunk.get(key)
        if isinstance(value, list):
            parts.extend(str(item) for item in value)
        elif isinstance(value, str):
            parts.append(value)
    return "\n".join(part for part in parts if part)


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", required=True, type=Path)
    parser.add_argument("--model-dir", required=True, type=Path)
    parser.add_argument("--batch-size", type=int, default=32)
    parser.add_argument("--reuse-candidate", type=Path)
    args = parser.parse_args(list(argv) if argv is not None else None)
    metadata = json.loads((args.candidate / "metadata.json").read_text(encoding="utf-8"))
    expected_tokenizer = metadata.get("build_parameters",{}).get("tokenizer_sha256")
    if expected_tokenizer and hashlib.sha256((args.model_dir / "tokenizer.json").read_bytes()).hexdigest() != expected_tokenizer:
        raise ValueError("candidate tokenizer fingerprint does not match embedding model")
    provider = OnnxEmbeddingProvider(args.model_dir)
    identity = hashlib.sha256()
    for path in (args.model_dir / "model.onnx", args.model_dir / "tokenizer.json", Path(__file__), Path(__file__).parent / "adapters" / "onnx.py"):
        identity.update(hashlib.sha256(path.read_bytes()).digest())
    identity.update(f"{provider.model_id}:{provider.dimensions}:max_length=512".encode())
    count = build_candidate_vectors(args.candidate, provider, batch_size=args.batch_size,
                                    reuse_candidate=args.reuse_candidate,
                                    embedding_fingerprint=identity.hexdigest())
    print(json.dumps({"ok": True, "vector_count": count}, ensure_ascii=False))
    return 0
