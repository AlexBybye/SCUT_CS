"""Bounded local cross-encoder inference for course retrieval."""

from pathlib import Path
from threading import Lock
from typing import Sequence

from ..ports import RetrievedSource


class OnnxReranker:
    def __init__(self, directory: Path) -> None:
        self.directory = directory
        self._lock = Lock()
        self._model = None

    def _load(self):
        import numpy as np
        import onnxruntime as ort
        from tokenizers import Tokenizer

        tokenizer = Tokenizer.from_file(str(self.directory / "tokenizer.json"))
        for pad_token in ("<pad>", "[PAD]"):
            pad_id = tokenizer.token_to_id(pad_token)
            if pad_id is not None:
                break
        else:
            raise ValueError("reranker tokenizer has no known padding token")
        tokenizer.enable_padding(pad_id=pad_id, pad_token=pad_token)
        tokenizer.enable_truncation(max_length=512, strategy="only_second")
        options = ort.SessionOptions()
        options.intra_op_num_threads = 2
        options.inter_op_num_threads = 1
        session = ort.InferenceSession(str(self.directory / "model.onnx"), options,
                                       providers=["CPUExecutionProvider"])
        return np, tokenizer, session

    def rerank(self, query: str, candidates: Sequence[RetrievedSource]) -> list[RetrievedSource]:
        # A busy local worker falls back to fusion without queuing behind inference.
        if not self._lock.acquire(blocking=False):
            raise RuntimeError("local reranker is busy")
        try:
            if self._model is None:
                self._model = self._load()
            np, tokenizer, session = self._model
            names = {v.name for v in session.get_inputs()}
            scores = []
            for start in range(0, len(candidates), 8):
                batch = candidates[start:start + 8]
                pairs = [(query[:240], f"{s.source_title[:160]}\n{s.text[:4000]}") for s in batch]
                encoded = tokenizer.encode_batch(pairs)
                arrays = {
                    "input_ids": [item.ids for item in encoded],
                    "attention_mask": [item.attention_mask for item in encoded],
                    "token_type_ids": [item.type_ids for item in encoded],
                }
                logits = session.run(["logits"], {
                    name: np.asarray(values, dtype=np.int64)
                    for name, values in arrays.items() if name in names
                })[0]
                if logits.shape not in {(len(batch),), (len(batch), 1)} or not np.isfinite(logits).all():
                    raise ValueError("unexpected cross-encoder logits")
                scores.extend(logits.reshape(-1).tolist())
            indices = sorted(range(len(scores)), key=lambda i: (-scores[i], i))
            return [candidates[i] for i in indices]
        finally:
            self._lock.release()
