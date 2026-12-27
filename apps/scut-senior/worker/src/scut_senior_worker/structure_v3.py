"""Structure-aware extractive chunks (v3).

Logical units bind topic, question, solution and proof before token packing.
All emitted evidence is a contiguous exact source slice; locators and headings
are metadata, and any unavoidable split shares a parent for evidence traversal.
"""
from __future__ import annotations

from dataclasses import dataclass, replace
import re
from typing import Sequence

from .corpus_validator import _HEADING_RE, _LOCATOR_RE, _FENCE_RE

_MAJOR = re.compile(r"(?i)^\s*(?:\*\*)?(?:第[一二三四五六七八九十百\d]+[章节篇]|[一二三四五六七八九十百]+[、．.]|chapter\s+\d+|section\s+\d+|(?:[1-9]\d?\.){1,4}[1-9]\d?\s+(?:[\u3400-\u9fff]|[A-Za-z]{2}))")
_BOLD_TOPIC = re.compile(r"^\s*\*\*(?!定义\s*[:：]|定理\s*[:：]|证明\s*[:：]|解\s*[:：]|答案\s*[:：])(?:[（(]\d+[）)]\s*|\d+[.、]\s*)[^*\n]{1,90}\*\*\s*$")
_NEW_CONCEPT = re.compile(r"(?i)^\s*(?:\*\*)?(?:定义|定理|引理|命题|推论|公理|例题|例[一二三四五六七八九十\d]+|definition|theorem|lemma|corollary|example)\s*(?:\d+(?:\.\d+)*\s*)?[:：.]")
_PROOF = re.compile(r"(?im)^\s*(?:\*\*)?(?:证明(?:模板|过程)?|推导(?:过程)?|proof|derivation)\s*[:：]")
_SOLUTION = re.compile(r"(?im)^\s*(?:\*\*)?(?:参考答案|答案|解答|解析|解|answer|solution)\s*[:：]")
_ADMIN = re.compile(r"(?i)所有答案请|试卷上作答|考试形式|考试时间|考生须知|考生注意|答题纸|答题卡|闭卷考试|不得作弊|write\s+your\s+answers|close-book\s+exam|exam\s+time|misbehavior\s+at\s+exam")
_QUESTION_WORD = re.compile(r"(?i)[？?]|(?:试(?:证明|计算|求|分析)|请(?:证明|计算|说明)|求(?:出|解|证)|证明[:：]|计算[:：]|简述|判断|选择|指出|which\b|what\b|derive\b|calculate\b|compute\b|construct\b|given\b|find\b)")
_MAIN_Q = re.compile(r"(?i)^\s*(?:(?:[-*+]\s+)|(?:\*\*))?(?:(?:第\s*)?(\d{1,3})\s*(?:[、．]|\.(?!\d)|题[：:]?)|question\s+(\d{1,3})\b)\s*\S")
_STEM_START = re.compile(r"(?i)^\s*(?:given\b|consider\b|suppose\b|assume\b|there\s+(?:is|are)\b|for\s+(?:a|an|the)\b|write\s+a\s+function|已知|设|给定|某|下列|有一个|考虑|假设)")
_SUB_Q = re.compile(r"(?i)^\s*(?:\*\*)?[（(](\d{1,3})[）)]\s*\S")
_SECTION = re.compile(r"(?i)^\s*(?:\*\*)?(?:(?:[IVX]+|[一二三四五六七八九十]+|\d+)(?:\s*[.、．]\s*|\s+))?(?:单项选择题|多项选择题|选择题|填空题|判断题|简答题|计算题|应用题|解答题|编程题|select\s+the\s+correct|fill\s+in\s+the\s+blanks|multiple.choice|true\s+or\s+false|application\s+of\s+data\s+structure|algorithm\s+design|programming\s+(?:questions?|problems?))")
_TYPE_PATTERNS = (('choice',r'选择题|choice|select\s+the\s+correct'),('fill',r'填空题|blanks'),('judgment',r'判断题|true\s+or\s+false'),('short',r'简答题'),('calculation',r'计算题'),('application',r'应用题|application\s+of'),('solution',r'解答题'),('code',r'编程题|algorithm\s+design|programming'))
_ANSWER_ONLY = {'past_exam_answer','answer','solution'}
_EXAM = {'past_exam','practice_exam','past_exam_answer'}
_EXERCISE = {'exercise_solution','exercise'}
_END = re.compile(r"[。！？.!?；;][”’）)\]》]*\s*$")


@dataclass(frozen=True)
class Unit:
    start: int
    end: int
    ctx: tuple
    last_ctx: tuple
    mode: str
    parent: str
    qid: str | None = None
    section: str = ""
    role: str = "other"
    boundary: str = "continuation"


def document_mode(source,body=""):
    role=str(source.get("document_role","")).casefold()
    title=str(source.get("source_title",""))
    # Explicit source role precedes title heuristics; a review booklet can
    # legitimately contain exams, and a numbered lecture is not an exam.
    if role in _EXAM or role in _ANSWER_ONLY:return "exam"
    if role in _EXERCISE:return "exercise"
    if role=="review_outline":return "outline"
    if re.search(r"homework[- ]answers?|习题解答|作业答案",title,re.I):return "answer_notes"
    # Imported exam documents may have a historically generic note role.
    # Require visible exam-specific labels, not just arbitrary numbered lists.
    if re.search(r"(?i)final\s+exam|exam\s+paper|期末考试试卷|考试试卷",body[:4000]) and any(_SECTION.match(line) for line in body.splitlines()):
        return "exam"
    if role=="lecture_slides" or source.get("locator_type")=="slide":return "slide"
    if re.search(r"试卷|(?:期末|期中|模拟)考试|真题(?:及答案)?|exam(?:ination)?\b|test paper",title,re.I):return "exam"
    if re.search(r"课后题|习题(?:解答)?|作业题|练习题|problem set|exercises",title,re.I):return "exercise"
    if re.search(r"考试回忆|回忆版|考纲|复习提纲|复习大纲|考点清单|提纲|大纲",title):return "outline"
    if re.search(r"实验|实训|laboratory|experiment",title,re.I):return "lab"
    return "passage"


def _outside_structured_lines(text):
    """Yield only lines outside intact fenced code or display mathematics."""
    pos=0; fence=None; math=None
    for line in text.splitlines(keepends=True):
        clean=line.strip(); mark=_FENCE_RE.match(line.rstrip("\r\n"))
        if fence:
            if mark and mark.group(1)[0]==fence[0] and len(mark.group(1))>=fence[1]:fence=None
        elif math:
            if clean.endswith(math):math=None
        elif mark:
            marker=mark.group(1);fence=(marker[0],len(marker))
        elif clean.startswith(("$$",r"\[")):
            ending="$$" if clean.startswith("$$") else r"\]"
            if len(clean)<=2 or not clean.endswith(ending):math=ending
        else:
            yield pos,line
        pos+=len(line)


def _section_type(text):
    return next((name for name,pat in _TYPE_PATTERNS if re.search(pat,text,re.I)),"section")


def _role(text, mode, declared, qid=None):
    if len(text)<220 and _ADMIN.search(text) and not _QUESTION_WORD.search(text):return "other"
    if declared in _ANSWER_ONLY or mode=="answer_notes":return "answer"
    if qid is not None:return "question"
    # Outside question-bearing materials, an explicit solution label describes
    # the actual worked explanation; numbered note/proof steps never imply qid.
    if _SOLUTION.search(text):return "answer"
    if _PROOF.search(text) or re.search(r"(?im)^\s*(?:\*\*)?(?:推导|解释|说明|explanation)\s*[:：]",text):
        return "explanation"
    if re.search(r"(?im)^\s*(?:\*\*)?(?:定义|定理|引理|命题|definition|theorem|lemma)\s*(?:\d+(?:\.\d+)*\s*)?[:：]",text):
        return "definition"
    if re.search(r"(?im)^\s*(?:\*\*)?(?:例题|例[一二三四五六七八九十\d]+|example)\s*[:：]",text):
        return "example"
    if mode=="outline":return "outline"
    return "other"


def _region_units(body,start,end,ctx,mode,source,previous,has_sections):
    text=body[start:end]; sid=source["source_id"]; explicit=ctx[2]
    declared=str(source.get("document_role","")).casefold()
    same_ancestor=bool(previous and previous.ctx[3][:len(ctx[3])]==ctx[3])
    section=previous.section if same_ancestor else ""
    # A heading or new explicit question sets a semantic boundary independently
    # of physical page markers. New numbering after an explicit answer needs
    # stronger evidence than a numbered proof step.
    cuts=[(0, "explicit" if explicit else "continuation", explicit, section)]
    qid=explicit; in_solution=False; last_number=None
    if previous and previous.qid and same_ancestor and not explicit:
        qid=previous.qid
        m=re.search(r"q(\d+)$",qid)
        last_number=int(m.group(1)) if m else None
        in_solution=previous.role=="answer" or bool(_SOLUTION.search(body[previous.start:previous.end]))
        cuts[0]=(0,"continuation",qid,section)
    for off,line in _outside_structured_lines(text):
        stripped=line.strip()
        if not stripped:continue
        if _SECTION.match(line) and mode in {"exam","exercise"} and not explicit:
            section=_section_type(line);cuts.append((off,"section",None,section))
            qid=None;last_number=None;in_solution=False;continue
        if _MAJOR.match(line) or _BOLD_TOPIC.fullmatch(line.rstrip("\r\n")):
            if not explicit and not (mode=="exam" and has_sections and not section):
                cuts.append((off,"topic",None,section));qid=None;last_number=None;in_solution=False
            continue
        if mode in {"exam","exercise"} and not explicit and (section or not has_sections):
            main=_MAIN_Q.match(line); sub=_SUB_Q.match(line)
            if main:
                if _ADMIN.search(line):continue
                number=int(main.group(1) or main.group(2))
                # Only actual exercise stems or explicit exam/answer numbering.
                # A numbered solution step is a continuation unless clear new
                # question wording or a major question label follows.
                strong=bool(_QUESTION_WORD.search(line) or re.search(r"第\s*\d+\s*题|question\s+\d+",line,re.I))
                sequence=(last_number is None or number==last_number+1)
                tail=line[main.end()-1:]
                # Converted exams may restart their numbered list at "1."
                # for subparts as well as main stems. Keep repeated imperative
                # substeps under the current application parent unless they
                # have an independent stem or an explicit section boundary.
                repeated_sub=(section in {"application","calculation","solution","code"}
                              and last_number==number and not _STEM_START.match(tail))
                if repeated_sub:continue
                if (not in_solution and (mode=="exam" or strong or sequence)) or (in_solution and strong and (sequence or re.search(r"第\s*\d+\s*题|question\s+\d+",line,re.I))):
                    qid=f'{section+"-" if section else ""}q{number}'
                    cuts.append((off,"question",qid,section));last_number=number;in_solution=False
                    continue
            elif sub and section in {"choice","fill","judgment"} and not in_solution:
                number=int(sub.group(1))
                if last_number is None or number==last_number+1:
                    qid=f"{section}-q{number}"
                    cuts.append((off,"question",qid,section));last_number=number;continue
        if _SOLUTION.match(line):in_solution=True
        # Definitions/examples establish a new topic only in explanatory
        # notes; a proof or solution belongs with the existing theorem/exercise.
        if mode not in {"exam","exercise"} and _NEW_CONCEPT.match(line):
            cuts.append((off,"concept",None,section))
    # Last explicit boundary at the same offset wins.
    positions={off:(boundary,q,sect) for off,boundary,q,sect in cuts}
    offsets=sorted(positions)
    units=[]
    for a,b in zip(offsets,offsets[1:]+[len(text)]):
        if not text[a:b].strip():continue
        boundary,question,sect=positions[a]
        parent=f"{sid}:explicit:{explicit}" if explicit else f"{sid}:unit:{start+a}"
        role=_role(text[a:b],mode,declared,question)
        if question and declared in _ANSWER_ONLY and re.search(r"及答案|含答案|with\s+answers?",source["source_title"],re.I) and (sect or _QUESTION_WORD.search(text[a:b])):
            role="question"
        topic_ctx=ctx
        first=text[a:b].strip().splitlines()[0].strip("* ")
        if boundary in {"topic","section"}:
            # Preserve an observed section name as lookup metadata. The
            # prefix before a parenthetical commentary is a literal substring.
            heading=re.split(r"[（(](?:核心|重点|难点|说明)",first,maxsplit=1)[0].strip()
            if 2<=len(heading)<=90 and heading not in ctx[3]:
                topic_ctx=(ctx[0],ctx[1],ctx[2],(*ctx[3],heading))
        elif units and units[-1].ctx[3][:len(ctx[3])]==ctx[3] and len(units[-1].ctx[3])>len(ctx[3]):
            topic_ctx=(ctx[0],ctx[1],ctx[2],units[-1].ctx[3])
        elif same_ancestor and previous.section==sect and boundary in {"question","continuation","explicit"}:
            topic_ctx=(ctx[0],ctx[1],ctx[2],previous.ctx[3])
        units.append(Unit(start+a,start+b,topic_ctx,topic_ctx,mode,parent,question,sect,role,boundary))
    return units


def _page_transition(a:Unit,b:Unit):
    ap,asl,_,ah=a.last_ctx
    bp,bsl,_,bh=b.ctx
    if ah!=bh and ah[:len(bh)]!=bh and bh[:len(ah)]!=ah:return False
    return ((ap is not None and bp==ap+1 and asl is None and bsl is None)
            or (asl is not None and bsl==asl+1 and ap is None and bp is None))


def _logical_units(body,source,regions):
    mode=document_mode(source,body); out=[]; pending=None
    has_sections=mode in {"exam","exercise"} and any(_SECTION.match(line) for _,line in _outside_structured_lines(body))
    for start,end,ctx,title_only in regions:
        if not body[start:end].strip():continue
        if title_only:
            # A document/section heading is carried into its following
            # source context, never offered as a separate factual hit.
            pending=(start,end,ctx) if pending is None else (pending[0],end,ctx)
            continue
        actual="slide" if mode=="passage" and ctx[1] is not None else mode
        previous=out[-1] if out else None
        units=_region_units(body,start,end,ctx,actual,source,previous,has_sections)
        if not units:continue
        if pending:
            a,_,_=pending;units[0]=replace(units[0],start=a);pending=None
        first=units[0]
        if previous and _page_transition(previous,first) and first.boundary in {"continuation","explicit"}:
            # Keep a continuation of the same explicit or inferred exercise
            # or proof parent across adjacent pages. Slides remain separate
            # unless they explicitly identify the same question.
            same_q=bool(previous.qid and (previous.qid==first.qid or first.qid is None))
            proof=bool(_PROOF.search(body[previous.start:previous.end]) or previous.role in {"definition","explanation","answer"})
            incomplete=not _END.search(body[previous.start:previous.end].rstrip())
            if same_q or (actual!="slide" and (proof or incomplete) and first.boundary=="continuation"):
                q=previous.qid or first.qid
                role=previous.role if previous.role!="other" else first.role
                merged=replace(previous,end=first.end,last_ctx=first.last_ctx,qid=q,role=role)
                out[-1]=merged;units=units[1:]
        out.extend(units)
    if pending:
        # Trailing headings remain visible in the closest context, or in a
        # single genuine heading-only outline source if no body exists.
        a,b,ctx=pending
        if out:
            out[-1]=replace(out[-1],end=b,last_ctx=ctx)
        else:
            out.append(Unit(a,b,ctx,ctx,"outline",f'{source["source_id"]}:outline:{a}',role="outline"))
    joined=[]
    for unit in out:
        if joined:
            prev=joined[-1]
            prev_text=body[prev.start:prev.end].strip()
            curr_text=body[unit.start:unit.end].strip()
            same_location=prev.last_ctx[:2]==unit.ctx[:2]
            compatible_path=(prev.ctx[3]==unit.ctx[3] or prev.ctx[3]==unit.ctx[3][:len(prev.ctx[3])])
            # Short headers/section preludes, extraction fragments and a
            # title followed by its actual theorem/first question stay in
            # context. Never merge two distinct question IDs.
            prev_fragment=(len(prev_text)<55 and prev.role in {"other","outline"} and prev.qid is None and not _ADMIN.search(prev_text))
            section_intro=(prev.boundary in {"section","topic"} and prev.qid is None and prev.role in {"other","outline"} and len(prev_text)<160 and not _ADMIN.search(prev_text) and unit.boundary in {"question","concept"})
            curr_fragment=(len(curr_text)<20 and unit.qid is None and unit.boundary=="continuation" and unit.role in {"other","outline"})
            # Some slide decks use an entire physical page only for a title.
            # Attach it to adjacent substantive material rather than creating
            # a standalone evidence candidate from a repeated title.
            prior_title=prev_text in {source["source_title"],*prev.ctx[3]}
            current_title=curr_text in {source["source_title"],*unit.ctx[3]}
            adjacent_title=(not prev.qid and not unit.qid and _page_transition(prev,unit)
                            and (prior_title or current_title))
            if ((same_location and compatible_path and (prev_fragment or section_intro or curr_fragment)) or adjacent_title) and (not prev.qid or not unit.qid or prev.qid==unit.qid):
                if prev_fragment or section_intro or prior_title:
                    joined[-1]=replace(unit,start=prev.start,ctx=prev.ctx if adjacent_title else unit.ctx)
                else:
                    joined[-1]=replace(prev,end=unit.end,last_ctx=unit.last_ctx)
                continue
        joined.append(unit)
    # Consecutive same-page table-of-contents/heading-only entries are
    # an outline, not independent evidence claims. Preserve literal labels in
    # one contiguous context; a complete short theorem/rule ending in normal
    # sentence punctuation is not a heading merely because it is numbered.
    def title_unit(unit):
        raw=_LOCATOR_RE.sub("",body[unit.start:unit.end]).strip()
        labels=[line.strip().strip("#* ") for line in raw.splitlines() if line.strip()]
        titles={source["source_title"],*unit.ctx[3]}
        return (not unit.qid and unit.role in {"other","outline"} and len(raw)<=120
                and bool(labels) and all(line in titles or _MAJOR.match(line) for line in labels)
                and all(not _END.search(line) and not _QUESTION_WORD.search(line) for line in labels))
    outlines=[]; i=0
    while i<len(joined):
        first=joined[i]
        if not title_unit(first):
            outlines.append(first);i+=1;continue
        j=i+1
        while j<len(joined) and title_unit(joined[j]) and joined[j-1].last_ctx[:2]==joined[j].ctx[:2]:
            j+=1
        group=joined[i:j]
        if len(group)>1:
            # Common literal ancestry is metadata; all individual topic
            # labels remain visible in the original text of the outline.
            common=list(first.ctx[3])
            for member in group[1:]:
                common=common[:next((k for k,(a,b) in enumerate(zip(common,member.ctx[3])) if a!=b),min(len(common),len(member.ctx[3])))]
            if not common:common=[source["source_title"]]
            ctx=(first.ctx[0],first.ctx[1],None,tuple(common))
            last_ctx=(group[-1].last_ctx[0],group[-1].last_ctx[1],None,tuple(common))
            outlines.append(replace(first,end=group[-1].end,ctx=ctx,last_ctx=last_ctx,mode="outline",role="outline"))
        else:
            outlines.append(replace(first,mode="outline",role="outline"))
        i=j
    joined=outlines
    # A PDF list sometimes repeats "1." for every question. The number
    # is visible but cannot be used as a unique cross-paper identifier.
    # Disambiguate every such inferred group by its original source offset.
    from collections import defaultdict
    groups=defaultdict(set)
    for unit in joined:
        if unit.qid and ":explicit:" not in unit.parent:groups[unit.qid].add(unit.parent)
    joined=[replace(unit,qid=f"{unit.qid}@{unit.parent.rsplit(':',1)[-1]}") if unit.qid and len(groups[unit.qid])>1 else unit for unit in joined]
    return joined


def _locators(body,a,b,ctx):
    page,slide,_,_=ctx
    # Include only locator comments present in the exact evidence slice.
    current_page=page; current_slide=slide
    first_page=page;first_slide=slide
    for m in _LOCATOR_RE.finditer(body[a:b]):
        kind,value=m.group(1).casefold(),m.group(2).strip()
        if kind=="page":
            current_page=int(value);first_page=first_page or current_page;current_slide=None
        elif kind=="slide":
            current_slide=int(value);first_slide=first_slide or current_slide;current_page=None
    if current_page is not None:
        return "page",first_page or current_page,current_page
    if current_slide is not None:
        return "slide",first_slide or current_slide,current_slide
    return "heading",None,None


def _chunk_spans(text, max_chars, count_tokens):
    """Pack whole original paragraphs/formula/table atoms under both limits.

    Only a genuinely oversized atom is subdivided. Atomic math/images survive
    indivisibly; code uses real declarations/lines and table segments rows.
    """
    from .structure_index import _paragraphs, _split_bounded
    from .corpus_builder import _is_atomic_block

    def fits(a,b):
        return b-a<=max_chars and (count_tokens is None or count_tokens(text[a:b])<=512)
    if fits(0,len(text)):
        return [(0,len(text))]
    blocks=list(_paragraphs(text))
    if not blocks:return [(0,len(text))]
    atoms=[]
    for a,b,kind in blocks:
        if fits(a,b) or (kind=="formula" and _is_atomic_block(text[a:b].strip())):
            atoms.append((a,b));continue
        limit=max_chars
        if count_tokens is not None:
            total=count_tokens(text[a:b])
            room=max(32,512-count_tokens(""))
            limit=max(1,min(max_chars,int((b-a)*room/max(total,1)*.90)))
        for x,y in _split_bounded(text[a:b],limit,code=kind in {"code","table"}):
            # Tighten an oversized remainder without fragmenting atomic math.
            raw=text[a+x:a+y]
            if not fits(a+x,a+y) and not _is_atomic_block(raw.strip()) and y-x>1:
                tighter=max(1,min(y-x-1,int((y-x)*.70),max_chars))
                extra=list(_split_bounded(raw,tighter,code=kind in {"code","table"}))
                atoms.extend((a+x+i,a+x+j) for i,j in extra)
            else:atoms.append((a+x,a+y))
    chunks=[]
    for a,b in atoms:
        if chunks and fits(chunks[-1][0],b):
            chunks[-1]=(chunks[-1][0],b)
        else:chunks.append((a,b))
    # Rebalance a very short final tail using preceding whole atoms if feasible.
    # Exact trailing text/whitespace remains accounted for by the source span.
    if len(chunks)>1 and chunks[-1][1]-chunks[-1][0]<45:
        pa,pb=chunks[-2];ta,tb=chunks[-1]
        if fits(pa,tb):chunks[-2:]=[(pa,tb)]
        else:
            for a,_ in reversed(atoms):
                if pa<a<pb and fits(a,tb) and a-pa>=45:
                    chunks[-2:]=[(pa,a),(a,tb)];break
    return chunks


def chunk_document(*,parsed,source,markdown_path,knowledge_root,max_chunk_chars,preview=False,tokenizer=None):
    from .corpus_builder import _extract_assets,_is_image_preview_document,_is_atomic_block
    from .structure_index import _regions,_paragraphs,_split_bounded
    if preview and _is_image_preview_document(parsed):return []
    body=parsed.body;regions=list(_regions(body,source));out=[];sid=source["source_id"]
    units=_logical_units(body,source,regions)
    for unit in units:
        raw=body[unit.start:unit.end]
        # Explicit inline answer label is a useful evidence role boundary.
        # Question and solution share the same logical parent even when
        # individually indexed; do not split a non-exam proof into steps.
        labels=[m.start() for m in _SOLUTION.finditer(raw) if 0<m.start()<len(raw)] if unit.qid and unit.role=="question" else []
        cuts=[0]+labels+[len(raw)]
        for i,(left,right) in enumerate(zip(cuts,cuts[1:])):
            section=raw[left:right]
            role="answer" if i>0 else unit.role
            headings=unit.ctx[3]
            prefix="\n".join(str(v) for v in (source["source_title"],*headings,unit.qid) if v)
            count=(lambda value:len(tokenizer.encode(prefix+"\n"+value).ids)) if tokenizer is not None else None
            spans=_chunk_spans(section,max_chunk_chars,count)
            for x,y in spans:
                t=section[x:y]; trim_l=len(t)-len(t.lstrip());trim_r=len(t.rstrip())
                if trim_l>=trim_r:continue
                a=unit.start+left+x+trim_l;b=unit.start+left+x+trim_r
                text=body[a:b]
                # Recheck the actual strict token count for non-atomic text.
                # A source token too large to encode is explicitly retained,
                # never rewritten or arbitrarily truncated.
                pending=[(a,b)]
                while pending:
                    sa,sb=pending.pop(0);piece=body[sa:sb];p=piece.strip()
                    if not p:continue
                    l=len(piece)-len(piece.lstrip());r=len(piece.rstrip());sa+=l;sb=sa+r-l;piece=body[sa:sb]
                    table=bool(re.match(r"^\s*\|",piece))
                    if count and count(piece)>512 and (table or not _is_atomic_block(piece)) and len(piece)>1:
                        limit=max(1,min(len(piece)-1,int(len(piece)*max(32,512-count(""))/count(piece)*.85)))
                        split=list(_split_bounded(piece,limit,code=table))
                        if len(split)>1:
                            pending[:0]=[(sa+u,sa+v) for u,v in split];continue
                    kinds={k for _,_,k in _paragraphs(piece)}
                    kind=("question" if role=="question" else "answer" if role=="answer" else
                          next(iter(kinds)) if len(kinds)==1 and next(iter(kinds)) in {"code","formula","table"} else unit.mode)
                    if kind in {"exam","exercise"}:kind="passage"
                    final_role=role
                    if final_role=="other" and kind in {"code","formula"}:final_role=kind
                    # Locator start reflects the closest preceding stop in
                    # this exact logical source span (including a page break).
                    loc,ls,le=_locators(body,unit.start,sa,unit.ctx)
                    local_ctx=(le if loc=="page" else None,le if loc=="slide" else None,unit.qid,headings)
                    loc,ls,le=_locators(body,sa,sb,local_ctx)
                    out.append({"chunk_id":f"{sid}:r{sa}-{sb}","source_id":sid,"source_title":source["source_title"],
                        "course_id":source["course_id"],"text":piece,"assets":_extract_assets(piece,markdown_path,knowledge_root),
                        "heading_path":list(headings),"locator_type":loc,"locator_start":ls,"locator_end":le,
                        "question_id":unit.qid,"span_start":sa,"span_end":sb,"parent_id":unit.parent,
                        "evidence_ids":[],"kind":kind,"role":final_role})
    out.sort(key=lambda c:c["span_start"])
    # Validate coverage of every original searchable region, including
    # headings intentionally attached to their subsequent content. Only
    # intervening metadata/whitespace may be omitted; no evidence overlaps.
    last=-1
    for c in out:
        a,b=c["span_start"],c["span_end"]
        if a<last or body[a:b]!=c["text"]:raise ValueError(f"non-lossless source span at {a}")
        last=b
    j=0
    for a,b,_,_ in regions:
        pos=a
        while j<len(out) and out[j]["span_end"]<=a:j+=1
        k=j
        while k<len(out) and out[k]["span_start"]<b:
            c=out[k];ca,cb=c["span_start"],c["span_end"]
            if ca>pos and body[pos:min(ca,b)].strip():raise ValueError(f"uncovered content at {pos}")
            pos=max(pos,min(cb,b))
            if pos>=b:break
            k+=1
        if pos<b and body[pos:b].strip():raise ValueError(f"uncovered content at {pos}")
    if not out and body.strip():raise ValueError("no searchable source units")
    return out
