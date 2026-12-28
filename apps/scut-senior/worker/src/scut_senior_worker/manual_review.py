"""Mechanical tooling for human/ChatGPT direct document boundary review.

No semantic classification, splitting, topic extraction, OCR or model here.
Reading renders literal source text and offsets. A review is accepted only if
the reviewer explicitly assigns every source code point, including whitespace
or metadata, to an interval. Builder consumes the reviewed decisions verbatim.
"""
from __future__ import annotations

import argparse
import bisect
from collections import Counter
import csv
import hashlib
import json
import re
from decimal import Decimal
from pathlib import Path
from typing import Any

from .corpus_validator import parse_markdown, _LOCATOR_RE, _FENCE_RE

SCHEMA="manual-chunk-review-v1"
ROLES={"question","answer","explanation","definition","example","code","formula","outline","other"}
KINDS={"question","answer","passage","outline","formula","code","table","lab","slide"}
COLUMNS=["start","end","kind","role","parent","question","headings","topics","links","reason"]
# Optional overflow_reason is record field 11. Marker/heading metadata is not
# an evidence chunk; manual metadata ranges must still cover the literal text.
METADATA_REASONS={"whitespace","source_heading","locator_marker","cover_metadata","administrative_metadata","decorative_metadata","raw_numeric_log","duplicate_corrupt_text","archive_only"}
MAX_CHARS=1200


def sha_bytes(raw: bytes)->str:return hashlib.sha256(raw).hexdigest()
def sha_text(raw: str)->str:return sha_bytes(raw.encode("utf8"))
def read_json(path:Path):return json.loads(path.read_text(encoding="utf-8-sig"))
def write_json(path:Path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    temp=path.with_name(path.name+".tmp")
    temp.write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding="utf8")
    temp.replace(path)


def prepare(review_root:Path, knowledge:Path, reviewer_count:int=6):
    from .corpus_builder import _extract_assets
    review_root=review_root.resolve();knowledge=knowledge.resolve()
    if (review_root/"inventory.json").exists():raise ValueError("inventory already frozen; never overwrite review inputs")
    if not 1<=reviewer_count<=6:raise ValueError("reviewer count must be 1..6")
    with (knowledge/"manifest.csv").open(encoding="utf-8-sig",newline="") as f:
        rows=list(csv.DictReader(f))
    records=[]
    for ordinal,row in enumerate((r for r in rows if r["status"].strip()=="passed"),1):
        path=(knowledge/row["output_md"]).resolve()
        if not path.is_relative_to(knowledge) or not path.is_file():raise ValueError("invalid source path")
        parsed=parse_markdown(path);body=parsed.body
        records.append({"ordinal":ordinal,"source_id":row["source_id"],"course_id":row["course"],
                        "title":row["title"],"document_role":row["document_role"],"locator_type":row["locator_type"],
                        "year":row["year"],"relative_md":row["output_md"].replace("\\","/"),
                        "file_sha256":sha_bytes(path.read_bytes()),"body_sha256":sha_text(body),
                        "chars":len(body),"lines":len(body.splitlines()),"preview":row["preview"],
                        "assets":_extract_assets(body,path,knowledge)})
    if not records or len({r["source_id"] for r in records})!=len(records):raise ValueError("duplicate/empty source inventory")
    # Contiguous material-order shards, balanced only by literal character
    # count (not topic, inferred semantics, or automated boundary difficulty).
    total=sum(r["chars"] for r in records);queue={f"r{i}":[] for i in range(1,reviewer_count+1)}
    current=1;used=0
    for index,r in enumerate(records):
        queue[f"r{current}"].append(r["source_id"]);r["reviewer"]=f"r{current}";used+=r["chars"]
        if current<reviewer_count and used>=total*current/reviewer_count and len(records)-index-1>=reviewer_count-current:
            current+=1
    manifest={"schema":SCHEMA,"knowledge_root":str(knowledge),"manifest_sha256":sha_bytes((knowledge/"manifest.csv").read_bytes()),
              "source_count":len(records),"total_chars":total,"sources":records}
    write_json(review_root/"inventory.json",manifest)
    write_json(review_root/"assignments.json",queue)
    for reviewer,ids in queue.items():
        write_json(review_root/"queues"/f"{reviewer}.json",{"reviewer":reviewer,"source_ids":ids})
    write_json(review_root/"schema.json",{"schema":SCHEMA,"record_columns":COLUMNS,
        "optional_record_field":"overflow_reason",
        "review_object":{"schema":SCHEMA,"source_id":"...","body_sha256":"...","reviewer":"rN","records":[[0,20,"metadata","metadata",None,None,[],[],[],"source_heading"],[20,100,"passage","explanation","p1",None,["literal heading"],["human topic"],[],"human rationale"]]},
        "allowed_roles":sorted(ROLES),"allowed_kinds":sorted(KINDS|{"metadata"}),
        "metadata_reasons":sorted(METADATA_REASONS),
        "offsets":"Python Unicode codepoints; start inclusive, end exclusive; entire [0,chars) must be continuously covered.",
        "links":"Integer review record number (1-based), or source_id#recordNumber. Must target actual evidence interval; no automatic links.",
        "locator":"Mechanical extraction of explicit source page/slide markers; no inferred page numbers. headings and all semantic fields are supplied by reviewer.",
        "max_chunk_chars":1200,"max_bge_tokens":512,"overflow":"Only explicit human reason plus actual atomic formula/image/code exception; no automatic splitting."
    })
    return {"source_count":len(records),"total_chars":total,"queues":{k:{"count":len(v),"first":v[0] if v else None,"last":v[-1] if v else None,"chars":sum(r["chars"] for r in records if r["reviewer"]==k)} for k,v in queue.items()}}


def inventory(review_root:Path):
    data=read_json(review_root/"inventory.json")
    if data["schema"]!=SCHEMA:raise ValueError("manual review inventory version mismatch")
    root=Path(data["knowledge_root"]).resolve()
    if sha_bytes((root/"manifest.csv").read_bytes())!=data["manifest_sha256"]:raise ValueError("source manifest changed since review frozen")
    return data,root,{r["source_id"]:r for r in data["sources"]}


def read_text(review_root:Path, source_id:str):
    _,root,byid=inventory(review_root)
    entry=byid[source_id];path=(root/entry["relative_md"]).resolve()
    if not path.is_relative_to(root) or sha_bytes(path.read_bytes())!=entry["file_sha256"]:
        raise ValueError(f"{source_id}: source changed")
    parsed=parse_markdown(path)
    if sha_text(parsed.body)!=entry["body_sha256"] or len(parsed.body)!=entry["chars"]:
        raise ValueError(f"{source_id}: body changed")
    return entry,path,parsed.body


def render(review_root,source_id,offset,chars):
    entry,path,body=read_text(review_root,source_id)
    if not (0<=offset<=len(body)) or chars<1:raise ValueError("invalid read offset")
    limit=min(len(body),offset+chars)
    # Only a mechanical display page. Prefer a newline at its end to avoid
    # cutting a visible line, but never make a semantic boundary decision.
    if limit<len(body):
        cut=body.rfind("\n",offset,limit)
        if cut>=offset+chars//2:limit=cut+1
    print(json.dumps({"source_id":source_id,"reviewer":entry["reviewer"],"title":entry["title"],
        "course_id":entry["course_id"],"document_role":entry["document_role"],"body_sha256":entry["body_sha256"],
        "chars":len(body),"read_offset":offset,"next_offset":limit,"complete":limit==len(body)},ensure_ascii=False))
    line=body.count("\n",0,offset)+1;pos=offset
    for text in body[offset:limit].splitlines(keepends=True):
        end=pos+len(text)
        # The displayed line contents are literal; offset boundaries include
        # original newline/whitespace. Oversize lines may be paged by offset.
        print(f"L{line:06d} [{pos},{end}) | "+text.rstrip("\n"))
        pos=end;line+=text.count("\n")
    if pos!=limit:raise ValueError("display span accounting error")


def _locator_marks(body):
    """Mechanical explicit marker scan outside literal code/math blocks."""
    offset=0;fence=None;math_end=None;marks=[]
    for line in body.splitlines(keepends=True):
        stripped=line.strip();match=_FENCE_RE.match(line.rstrip("\r\n"))
        if fence:
            if match and match.group(1)[0]==fence[0] and len(match.group(1))>=fence[1]:fence=None
        elif math_end:
            if stripped.endswith(math_end):math_end=None
        elif match:
            marker=match.group(1);fence=(marker[0],len(marker))
        elif stripped.startswith(("$$",r"\[")):
            ending="$$" if stripped.startswith("$$") else r"\]"
            if len(stripped)<=2 or not stripped.endswith(ending):math_end=ending
        else:
            for m in _LOCATOR_RE.finditer(line):
                marks.append((offset+m.start(),offset+m.end(),m.group(1).casefold(),m.group(2).strip()))
        offset+=len(line)
    return marks


def _literal_locators(marks,a,b,headings):
    page=slide=None
    first_page=first_slide=None
    for start,end,kind,value in marks:
        if start>=b:break
        if kind=="page":
            page=int(value);slide=None
            if start<a:first_page=page;first_slide=None
            else:first_page=first_page or page
        elif kind=="slide":
            slide=int(value);page=None
            if start<a:first_slide=slide;first_page=None
            else:first_slide=first_slide or slide
    if page is not None:
        if first_page is None or page<first_page:raise ValueError("locator range not monotonic")
        return "page",first_page,page
    if slide is not None:
        if first_slide is None or slide<first_slide:raise ValueError("locator range not monotonic")
        return "slide",first_slide,slide
    return ("heading" if headings else "none"),None,None



def _literal_math_spans(body):
    """Pair exact display delimiters outside fenced code.

    The closing delimiter can be followed by a score or punctuation. Do not
    extend it to a later line merely because the line has trailing prose.
    """
    ranges=[];start=0;offset=0;fence=None
    for line in body.splitlines(keepends=True):
        mark=_FENCE_RE.match(line.rstrip("\r\n"))
        if fence:
            if mark and mark.group(1)[0]==fence[0] and len(mark.group(1))>=fence[1]:
                fence=None;start=offset+len(line)
        elif mark:
            if start<offset:ranges.append((start,offset))
            marker=mark.group(1);fence=(marker[0],len(marker))
        offset+=len(line)
    if not fence and start<len(body):ranges.append((start,len(body)))
    protected=[]
    for a,b in ranges:
        i=a;opening=None;kind=None;inline_open=False
        while i<b:
            if opening is None:
                if body[i] in "\r\n":
                    inline_open=False
                if body.startswith("$$",i) and (i==a or body[i-1]!="\\"):
                    # A transcribed table may retain an orphan closing $$ at
                    # the end of a cell. It cannot open a display in a closed
                    # HTML cell. Genuine opened displays still close normally.
                    if re.match(r"\$\$[ \t]*</t[dh]>", body[i:i+40], flags=re.IGNORECASE):
                        i+=2;continue
                    # PDF font extraction can map two subscripts to literal
                    # dollar signs directly after a mathematical alphanumeric
                    # glyph (e.g. 𝑏$$𝑥$).  This is not a Markdown display opener.
                    # Once a genuine display is open, its closing $$ remains
                    # protected even following such a glyph.
                    if i>a and 0x1D400 <= ord(body[i-1]) <= 0x1D7FF:
                        j=body.find("$$",i+2,b)
                        while j>=0 and body[j-1]=="\\":
                            j=body.find("$$",j+2,b)
                        if j>=0:
                            # Keep a real adjacent display if it has a closing
                            # pair before the next source locator, or a
                            # standalone closing line even across a locator.
                            # Only reject ambiguous pairs separated by explicit
                            # source-page boundaries: PDF subscript corruption.
                            locator_between=_LOCATOR_RE.search(body,i+2,j)
                            closing_line=body.rfind("\n",i+2,j)+1
                            same_line_end=body.find("\n",j+2,b)
                            if same_line_end<0:same_line_end=b
                            # A new line starting a complete $$...$$ pair
                            # cannot be the closing delimiter of this malformed
                            # preceding subscript token.
                            standalone_new_pair=(not body[closing_line:j].strip()
                                and body.find("$$",j+2,same_line_end)>=0)
                            if standalone_new_pair or (locator_between and body[closing_line:j].strip()):
                                i+=2;continue
                        else:
                            i+=2;continue
                    # A transcribed inline formula can contain an accidental
                    # double dollar, e.g. $T_2=$$(n+1)X_i$.  Only ignore the
                    # inner pair where the next unescaped delimiter on this
                    # same line is a *single* dollar, i.e. the existing inline
                    # context has a closing delimiter.  Do not allow a malformed
                    # inline token to swallow subsequent independent displays.
                    if inline_open:
                        j=i+2
                        while j<b and body[j] not in "\r\n":
                            if body[j]=="$" and body[j-1]!="\\":
                                break
                            j+=1
                        if j<b and body[j]=="$" and not body.startswith("$$",j):
                            i+=2;continue
                    inline_open=False
                    opening=i;kind="$$";i+=2;continue
                if body.startswith(r"\[",i):
                    inline_open=False
                    opening=i;kind=r"\]";i+=2;continue
                if body[i]=="$" and (i==a or body[i-1]!="\\"):
                    inline_open=not inline_open
            elif body.startswith(kind,i) and (kind!="$$" or i==a or body[i-1]!="\\"):
                protected.append((opening,i+2));opening=None;kind=None;inline_open=False;i+=2;continue
            i+=1
    return protected

def validate_review(review_root:Path,source_id:str,*,tokenizer=None,require_links=False):
    from .corpus_builder import _extract_assets,_is_atomic_block
    entry,path,body=read_text(review_root,source_id);_,root,byid=inventory(review_root)
    review=read_json(review_root/"reviews"/f"{source_id}.json")
    if review.get("schema")!=SCHEMA or review.get("source_id")!=source_id or review.get("body_sha256")!=entry["body_sha256"] or review.get("reviewer")!=entry["reviewer"]:
        raise ValueError(f"{source_id}: review identity/hash/assignment mismatch")
    records=review.get("records")
    if not isinstance(records,list) or not records:raise ValueError("empty manual review")
    from .structure_index import _INLINE
    # Syntax validation only: an explicitly reviewed boundary may not cut an
    # intact Markdown image or mathematical delimiter pair. No boundaries are
    # proposed or changed by this checker.
    protected=_literal_math_spans(body)
    protected.extend((m.start(),m.end()) for m in _INLINE.finditer(body))
    marks=_locator_marks(body)
    protected.extend((a,b) for a,b,_,_ in marks)
    chunks=[];meta={};all_assets=set();pos=0;overflow=[];question_parents={};duplicate_ranges=[];raw_numeric_proven=False

    for i,rec in enumerate(records,1):
        if not isinstance(rec,list) or len(rec) not in (10,11):raise ValueError(f"record {i}: wrong fields")
        a,b,kind,role,parent,qid,headings,topics,links,reason=rec[:10]
        if type(a)!=int or type(b)!=int or not a==pos<b<=len(body):raise ValueError(f"record {i}: intervals must cover original exactly at {pos}")
        if any(x<a<y or x<b<y for x,y in protected):
            raise ValueError(f"record {i}: manually chosen boundary cuts a literal math/image/locator token")
        pos=b;raw=body[a:b]
        if not isinstance(reason,str) or not reason.strip():raise ValueError(f"record {i}: reviewer rationale required")
        if not all(isinstance(v,list) for v in (headings,topics,links)) or not all(isinstance(x,str) and x.strip() for x in (*headings,*topics)):
            raise ValueError(f"record {i}: invalid headings/topics/links")
        assets=_extract_assets(raw,path,root)
        if kind=="metadata":
            reason_code=reason.split(":",1)[0]
            if role!="metadata" or parent is not None or qid is not None or topics or links or (assets and reason_code!="archive_only"):
                raise ValueError(f"record {i}: metadata cannot hide assets or evidence associations")
            if reason.split(":",1)[0] not in METADATA_REASONS:raise ValueError(f"record {i}: explicit metadata reason required")
            if reason_code=="archive_only":
                # Task requires raw provenance, not indexing all archival text.
                # Explicit reviewed boundaries only; no derived text or concepts.
                proofs=review.get("archive_only_review",[])
                matches=[x for x in proofs if isinstance(x,dict) and x.get("range")==[a,b]] if isinstance(proofs,list) else []
                if len(matches)!=1:raise ValueError(f"record {i}: archive-only range needs explicit review proof")
                proof=matches[0]
                if (proof.get("raw_range_sha256")!=sha_text(raw) or not isinstance(proof.get("reason"),str) or not proof["reason"].strip()
                    or not isinstance(proof.get("assets"),list) or sorted(proof["assets"])!=sorted(assets) or headings):
                    raise ValueError(f"record {i}: invalid archive-only proof or unexpected derived metadata")
                all_assets.update(assets)
            if reason_code=="whitespace" and raw.strip():raise ValueError(f"record {i}: non-whitespace marked whitespace")
            if reason_code=="locator_marker" and _LOCATOR_RE.sub("",raw).strip():
                raise ValueError(f"record {i}: locator_marker metadata includes non-marker text")
            if reason_code=="duplicate_corrupt_text":
                # A reviewer explicitly identifies an irrecoverably corrupt duplicate
                # and its intact equivalent, not an automatically detected match.
                proofs=review.get("corrupt_duplicate_review",[])
                if not isinstance(proofs,list):raise ValueError("corrupt duplicate review must be a list")
                matches=[x for x in proofs if isinstance(x,dict) and x.get("range")==[a,b]]
                if len(matches)!=1:raise ValueError(f"record {i}: corrupt duplicate needs one explicit proof")
                proof=matches[0]
                refs=proof.get("equivalent_evidence_records")
                if (proof.get("raw_range_sha256")!=sha_text(raw) or not isinstance(proof.get("reason"),str) or not proof["reason"].strip()
                    or not isinstance(refs,list) or not refs or any(type(x)!=int or x==i or not 1<=x<=len(records) for x in refs)):
                    raise ValueError(f"record {i}: corrupt duplicate proof missing hash, rationale or intact evidence records")
                duplicate_ranges.append((i,refs))
            if reason_code=="raw_numeric_log":
                # Explicit reviewer classification only. Verify the entire
                # identified range consists of scalar numeric data records;
                # any header/summary/prose must be reviewed as evidence.
                audit=review.get("raw_data_review")
                if not isinstance(audit,dict) or audit.get("method")!="manual_classification_format_verification" or not audit.get("reason"):
                    raise ValueError(f"record {i}: raw numeric exception requires explicit reviewer classification audit")
                samples=audit.get("observed_ranges")
                if not isinstance(samples,list) or len(samples)<3 or any(not isinstance(pair,list) or len(pair)!=2 or not all(type(x)==int for x in pair) or not 0<=pair[0]<pair[1]<=len(body) for pair in samples):
                    raise ValueError(f"record {i}: raw data review requires literal head/middle/tail sample offsets")
                if not any(x[0]<=a<x[1] for x in samples) or not any(x[0]<(a+b)//2<x[1] for x in samples) or not any(x[0]<b<=x[1] for x in samples):
                    raise ValueError(f"record {i}: raw data sample offsets must cover head/middle/tail")
                values=[line.strip() for line in raw.splitlines() if line.strip()]
                if not values or not all(re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?",v) and Decimal(v).is_finite() for v in values):
                    raise ValueError(f"record {i}: raw numeric range contains nonnumeric content")
                if audit.get("numeric_rows")!=len(values) or audit.get("raw_range_sha256")!=sha_text(raw) or audit.get("source_file_sha256")!=entry["file_sha256"]:
                    raise ValueError(f"record {i}: reviewer raw numeric proof hash/row count mismatch")
                raw_numeric_proven=True
            continue
        if kind not in KINDS or role not in ROLES or not isinstance(parent,str) or not parent.strip() or (qid is not None and (not isinstance(qid,str) or not qid.strip())):
            raise ValueError(f"record {i}: manually chosen kind/role/parent/question missing")
        if role=="question" and not qid:raise ValueError(f"record {i}: question must have explicit reviewer question ID")
        if qid:
            prior=question_parents.setdefault(qid,parent)
            if prior!=parent:raise ValueError(f"record {i}: one reviewed question ID has multiple parents")
        if not raw.strip():raise ValueError(f"record {i}: whitespace-only evidence")
        if any(h not in body and h!=entry["title"] for h in headings):raise ValueError(f"record {i}: heading must be literal in source or exact source title")
        left=len(raw)-len(raw.lstrip());right=len(raw.rstrip());start=a+left;end=a+right;text=body[start:end]
        if len(text)>MAX_CHARS and not (_is_atomic_block(text) or kind=="code"):
            raise ValueError(f"record {i}: char budget exceeded; reviewer must revise boundary")
        if tokenizer is not None:
            prefix="\n".join(str(x) for x in (entry["title"],*headings,qid,text) if x)
            tokens=len(tokenizer.encode(prefix).ids)
            if tokens>512:
                if len(rec)!=11 or not isinstance(rec[10],str) or not rec[10].strip() or not (_is_atomic_block(text) or kind=="code"):
                    raise ValueError(f"record {i}: {tokens} tokens; manual revised boundary/atomic overflow reason required")
                overflow.append({"record":i,"tokens":tokens,"reason":rec[10]})
        locator,ls,le=_literal_locators(marks,start,end,headings)
        cid=f"{source_id}:r{start}-{end}"
        chunks.append({"chunk_id":cid,"source_id":source_id,"source_title":entry["title"],"course_id":entry["course_id"],
            "text":text,"assets":assets,"heading_path":headings,"locator_type":locator,"locator_start":ls,"locator_end":le,
            "question_id":qid,"span_start":start,"span_end":end,"parent_id":f"{source_id}:manual:{parent}",
            "evidence_ids":[],"kind":kind,"role":role})
        meta[i]={"chunk_id":cid,"topics":topics,"links":links}
        all_assets.update(assets)
    for i,refs in duplicate_ranges:
        if any(ref not in meta for ref in refs):raise ValueError(f"record {i}: corrupt duplicate must reference indexed evidence")
    if pos!=len(body):raise ValueError(f"{source_id}: uncovered tail {pos}:{len(body)}")
    if all_assets!=set(entry["assets"]):raise ValueError(f"{source_id}: necessary asset reference set changed")
    raw_data_only=not chunks and raw_numeric_proven
    archive_only_source=not chunks and all(rec[2]=="metadata" and rec[9].split(":",1)[0]=="archive_only" for rec in records)
    if not chunks and not raw_data_only and not archive_only_source and str(entry["preview"]).strip().casefold() not in {"true","page-image"}:raise ValueError(f"{source_id}: non-preview source has no evidence entries")
    for i,m in meta.items():
        for link in m["links"]:
            if type(link)==int:
                if link==i or link not in meta:raise ValueError(f"record {i}: invalid local evidence reference")
            elif isinstance(link,str) and "#" in link:
                target,num=link.rsplit("#",1)
                if target not in byid or byid[target]["course_id"]!=entry["course_id"] or not num.isdigit() or int(num)<1:
                    raise ValueError(f"record {i}: invalid external evidence reference")
                if target==source_id and int(num)==i:raise ValueError("self evidence reference")
                if require_links and not (review_root/"reviews"/f"{target}.json").is_file():raise ValueError("external evidence review missing")
            else:raise ValueError(f"record {i}: evidence references must be integer record ID or source#record")
    return {"source_id":source_id,"reviewer":entry["reviewer"],"records":len(records),"chunks":chunks,"metadata":meta,"overflow":overflow,"raw_data_review":review.get("raw_data_review"),"raw_data_only":raw_data_only,"archive_only_source":archive_only_source,"review_sha256":sha_bytes((review_root/"reviews"/f"{source_id}.json").read_bytes())}



def load_complete_reviews(review_root:Path, knowledge_root:Path, expected_source_ids:set[str], tokenizer):
    """Fail closed unless every frozen source is explicitly reviewed and valid."""
    data,root,byid=inventory(review_root)
    if root!=knowledge_root.resolve() or set(byid)!=expected_source_ids:
        raise ValueError("manual inventory differs from fixed checkout sources")
    actual={p.stem for p in (review_root/"reviews").glob("*.json")}
    missing=expected_source_ids-actual
    extra=actual-expected_source_ids
    if missing or extra:
        raise ValueError(f"manual reviews incomplete: {len(missing)} missing, {len(extra)} unexpected")
    if tokenizer is None:raise ValueError("manual production build requires the existing tokenizer for exact token-budget validation")
    validated={sid:validate_review(review_root,sid,tokenizer=tokenizer,require_links=True)
               for sid in (r["source_id"] for r in data["sources"])}
    # Resolve only explicitly selected reviewer record references. No implicit
    # parent adjacency, concept matching, or cross-document question pairing.
    for sid,result in validated.items():
        for ordinal,record in result["metadata"].items():
            targets=[]
            for link in record["links"]:
                if type(link)==int:target_sid,target_record=sid,link
                else:
                    target_sid,n=link.rsplit("#",1);target_record=int(n)
                target=validated[target_sid]["metadata"].get(target_record)
                if not target or target["chunk_id"]==record["chunk_id"]:
                    raise ValueError(f"{sid}#{ordinal}: explicit evidence link does not identify an evidence interval")
                if target["chunk_id"] not in targets:targets.append(target["chunk_id"])
            record["resolved_links"]=targets
    hashes={sid:result["review_sha256"] for sid,result in validated.items()}
    digest=sha_text(json.dumps(hashes,ensure_ascii=False,sort_keys=True,separators=(",",":")))
    return validated,digest


def build_manual_study_index(course_id,chunks,sources,reviews):
    """Construct existing index schema solely from manually labelled concepts/links."""
    from collections import defaultdict
    parents=defaultdict(list)
    metadata={key:defaultdict(list) for key in ("year","kind","role","source_id")}
    source_map={s["source_id"]:s for s in sources}
    by_id={chunk["chunk_id"]:chunk for chunk in chunks}
    manual_by_id={record["chunk_id"]:record for sid in source_map for record in reviews[sid]["metadata"].values()}
    concepts={}
    for chunk in chunks:
        sid=chunk["source_id"];cid=chunk["chunk_id"];src=source_map[sid]
        manual=manual_by_id.get(cid)
        if manual is None:raise ValueError(f"{cid}: no explicit manual provenance")
        chunk["evidence_ids"]=list(manual["resolved_links"])
        if any(target not in by_id for target in chunk["evidence_ids"]):raise ValueError(f"{cid}: evidence target outside course")
        parents[chunk["parent_id"]].append(cid)
        for key,value in (("year",src.get("year")),("kind",chunk["kind"]),("role",chunk["role"]),("source_id",sid)):
            if value is not None:metadata[key][str(value)].append(cid)
        for topic in manual["topics"]:
            entry=concepts.setdefault(topic,{"aliases":[],"broader":[],"related":[],"chunk_ids":[]})
            if cid not in entry["chunk_ids"]:entry["chunk_ids"].append(cid)
    coverage={name:dict(Counter(by_id[cid]["role"] for cid in entry["chunk_ids"])) for name,entry in concepts.items()}
    return {"parents":dict(parents),"concepts":concepts,"coverage":coverage,
            "metadata":{key:dict(val) for key,val in metadata.items()}}


def status(review_root):
    data,_,byid=inventory(review_root)
    actual={p.stem for p in (review_root/"reviews").glob("*.json")} if (review_root/"reviews").is_dir() else set()
    if actual-set(byid):raise ValueError("unexpected review source IDs")
    queue=read_json(review_root/"assignments.json")
    validated=set();raw_data_sources=set()
    for sid in actual:
        proof=review_root/"validated"/f"{sid}.json"
        if proof.is_file():
            marker=read_json(proof)
            if marker.get("review_sha256")==sha_bytes((review_root/"reviews"/f"{sid}.json").read_bytes()) and marker.get("body_sha256")==byid[sid]["body_sha256"]:
                validated.add(sid)
                if marker.get("raw_data_review"):raw_data_sources.add(sid)
    return {"source_count":len(byid),"submitted":len(actual),"validated":len(validated),"manual_text_reviews":len(validated-raw_data_sources),"manual_raw_data_classifications":len(raw_data_sources),"remaining":len(byid)-len(validated),
            "reviews":{r:{"assigned":len(ids),"submitted":sum(s in actual for s in ids),"validated":sum(s in validated for s in ids),"next":next((s for s in ids if s not in validated),None)} for r,ids in queue.items()}}



def submit(review_root:Path, review_path:Path, replace_draft=False):
    review=read_json(review_path)
    _,_,byid=inventory(review_root);sid=review.get("source_id")
    if sid not in byid:raise ValueError("unknown review source")
    dest=review_root/"reviews"/f"{sid}.json"
    if dest.exists():
        proof=review_root/"validated"/f"{sid}.json"
        if proof.exists() and read_json(proof).get("review_sha256")==sha_bytes(dest.read_bytes()):
            raise ValueError("completed validated review is immutable; do not overwrite")
        if not replace_draft:raise ValueError("existing draft requires explicit --replace-draft")
    write_json(dest,review)
    return {"submitted":sid,"draft":True,"path":str(dest)}


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--review-root",type=Path,required=True)
    subs=parser.add_subparsers(dest="command",required=True)
    prep=subs.add_parser("prepare");prep.add_argument("--knowledge",type=Path,required=True);prep.add_argument("--reviewers",type=int,default=6)
    rd=subs.add_parser("read");rd.add_argument("--source-id");rd.add_argument("--reviewer");rd.add_argument("--offset",type=int,default=0);rd.add_argument("--chars",type=int,default=12000)
    val=subs.add_parser("validate");val.add_argument("--source-id",required=True);val.add_argument("--tokenizer",type=Path)
    subs.add_parser("status")
    sub=subs.add_parser("submit");sub.add_argument("--file",type=Path,required=True);sub.add_argument("--replace-draft",action="store_true")
    args=parser.parse_args(argv);root=args.review_root.resolve()
    if args.command=="prepare": result=prepare(root,args.knowledge,args.reviewers)
    elif args.command=="read":
        sid=args.source_id or status(root)["reviews"][args.reviewer]["next"]
        if sid is None:raise ValueError("no pending source")
        render(root,sid,args.offset,args.chars);return 0
    elif args.command=="validate":
        tok=None
        if args.tokenizer:
            from tokenizers import Tokenizer
            tok=Tokenizer.from_file(str(args.tokenizer))
        result=validate_review(root,args.source_id,tokenizer=tok)
        result["chunks"]=len(result["chunks"]);result.pop("metadata")
        if tok is not None:
            _,_,entries=inventory(root)
            write_json(root/"validated"/f"{args.source_id}.json",{
                "source_id":args.source_id,"body_sha256":entries[args.source_id]["body_sha256"],
                "review_sha256":result["review_sha256"],"records":result["records"],"chunks":result["chunks"],
                "overflow":result["overflow"],"raw_data_review":result["raw_data_review"]})
    elif args.command=="submit":result=submit(root,args.file,args.replace_draft)
    else:result=status(root)
    print(json.dumps(result,ensure_ascii=False,indent=2));return 0


if __name__=="__main__":
    raise SystemExit(main())
