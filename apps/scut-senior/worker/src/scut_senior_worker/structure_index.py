"""Offline, extractive structure and study index for course artifacts.

All spans refer to parsed.body. Derived concepts are lookup aids, never evidence.
"""
from __future__ import annotations

import re
from collections import Counter, defaultdict

STRUCTURE_VERSION = 'structure-v3'
ROLES = {'question', 'answer', 'explanation', 'definition', 'example', 'code', 'formula', 'outline', 'other'}
_COURSE_ALIASES = {
    'engineering_math_analysis_1': {'单调有界收敛定理': ('单调有界定理',)},
    'data_structure': {
        '链表': ('linked list',), '拓扑排序': ('topological sort',),
        '快速排序': ('quicksort', 'quick sort', 'quick-sort', '快排'), '哈夫曼': ('Huffman', 'Huffmann', '霍夫曼'),
        '深度优先搜索': ('DFS', 'depth-first search', 'depth-first traversal'),
        'AVL树': ('AVL', 'AVL tree', '平衡二叉树'),
    },
    'operating_systems': {'进程': ('process',), '死锁': ('deadlock',), '虚拟内存': ('virtual memory',)},
    'computer_networks': {'传输控制协议': ('TCP',), '互联网协议': ('IP',)},
}


def _role(text, source):
    declared = str(source.get('document_role', '')).casefold()
    if declared in {'past_exam_answer', 'answer', 'solution'}:
        return 'answer'
    if re.search(r'(?im)^\s*(?:答案|answer|solution|解答)\s*[:：]', text):
        return 'answer'
    if re.search(r'(?i)回忆版|回忆整理|考试回忆', str(source.get('source_title', ''))):
        return 'outline'
    if re.search(r'(?im)^\s*(?:def |class |function |```)', text):
        return 'code'
    if re.search(r'(?i)定义[：:]|\bdefinition\b', text):
        return 'definition'
    if re.search(r'(?i)例[题子]|\bexample\b', text):
        return 'example'
    if re.search(r'(?i)解析[：:]|\bexplanation\b', text):
        return 'explanation'
    if re.search(r'(?m)^\s*(?:[（(]\d+[）)]|\d+\.)\s*\S', text):
        return 'question'
    if re.search(r'\$\$|\\\[|公式[：:]', text):
        return 'formula'
    return 'other'


# Scan the original Markdown once. Page/heading markers are locator metadata,
# never an intermediate legacy retrieval chunk. All emitted spans address body.
_LIST_START = re.compile(r'^\s*(?:[-*+]\s+|(?:\d+[.、)]|[（(]\d+[）)])\s*\S)')
_LABEL = re.compile(r'(?i)^\s*(?:定义|定理|命题|性质|推论|例题|示例|证明|解析|答案|实验目的|实验原理|实验环境|实验任务|实验步骤|步骤\s*[一二三四五六七八九十\d]+|definition|theorem|example|proof|solution|objective|prerequisite|step\s+\d+)\s*[:：.]')
_FORMULA = re.compile(r'(?ms)^[ \t]*(?:\$\$.*?\$\$|\\\[.*?\\\])[ \t]*(?:\n|$)')
_INLINE = re.compile(r'!\[[^\]\n]*\]\([^\n)]*\)|(?<!\\)(?<!\$)\$(?!\$)(?:\\.|[^$\n])+?(?<!\\)\$(?!\$)|\\\([^\n]*?\\\)')
_Q_START = re.compile(r'(?i)^\s*(?:\*\*)?(?:(?:第\s*)?(\d{1,3})\s*(?:[.、．)]|题[：:]?)|[（(](\d{1,3})[）)]|question\s+(\d{1,3})\b)\s*\S')
_Q_SECTION = re.compile(r'(?i)^\s*(?:\*\*)?(?:(?:[IVX]+|[一二三四五六七八九十]+|\d+)\s*[.、．]\s*)?(?:单项选择题|多项选择题|选择题|填空题|判断题|简答题|计算题|应用题|解答题|编程题|select the correct|fill in the blanks|multiple.choice|true or false)')
_CODE_DECL = re.compile(r'(?m)^(?:async\s+def\s+\w+\s*\(|def\s+\w+\s*\(|class\s+\w+\b|(?:public\s+|private\s+|protected\s+|static\s+|final\s+|inline\s+|extern\s+)*(?:[A-Za-z_][\w:<>,*&\[\] ]+\s+)[A-Za-z_]\w*\s*\([^;\n]*\)\s*(?:\{|$))')


def _regions(body, source):
    from .corpus_validator import _LOCATOR_RE, _HEADING_RE, _FENCE_RE
    page = slide = question = None
    stack = []
    begin = None
    pending_heading = None
    fence = None
    math_end = None
    pos = 0
    def context():
        return (page, slide, question, tuple(stack) or (source['source_title'],))
    def emit(stop):
        nonlocal begin, pending_heading
        if begin is not None and body[begin:stop].strip():
            yield begin, stop, context(), False
            pending_heading = None
        elif pending_heading is not None:
            yield pending_heading[0], pending_heading[1], pending_heading[2], True
        begin = None
        pending_heading = None
    for line in body.splitlines(keepends=True):
        e = pos + len(line)
        clean = line.rstrip('\r\n')
        mark = _FENCE_RE.match(clean)
        if fence is not None:
            if mark and mark.group(1)[0] == fence[0] and len(mark.group(1)) >= fence[1]:
                fence = None
            pos = e; continue
        if math_end is not None:
            if clean.strip().endswith(math_end): math_end = None
            pos = e; continue
        if mark:
            if begin is None: begin = pos
            fence = (mark.group(1)[0], len(mark.group(1)))
            pos = e; continue
        stripped = clean.strip()
        if stripped.startswith('$$') and not (len(stripped)>2 and stripped.endswith('$$')):
            if begin is None: begin = pos
            math_end = '$$'; pos = e; continue
        if stripped.startswith(r'\[') and not stripped.endswith(r'\]'):
            if begin is None: begin = pos
            math_end = r'\]'; pos = e; continue
        markers = list(_LOCATOR_RE.finditer(clean))
        if markers:
            if clean[:markers[0].start()].strip():
                if begin is None: begin=pos
                yield from emit(pos+markers[0].start())
            else:
                yield from emit(pos)
            last = markers[0].start()
            for m in markers:
                if clean[last:m.start()].strip():
                    yield pos+last, pos+m.start(), context(), False
                kind,value=m.group(1).casefold(),m.group(2).strip()
                if kind=='page': page=int(value); slide=None
                elif kind=='slide': slide=int(value); page=None
                else: question=value
                last=m.end()
            if clean[last:].strip(): begin=pos+last
            pos=e; continue
        heading=_HEADING_RE.match(clean)
        if heading:
            yield from emit(pos)
            level=int(len(heading.group(1))); title=heading.group(2).strip()
            stack[:]=stack[:level-1]; stack.append(title)
            a=pos+heading.start(2); b=a+len(title)
            pending_heading=(a,b,context()); pos=e; continue
        if stripped and begin is None: begin=pos
        pos=e
    yield from emit(len(body))


def _paragraphs(text, split_lists=False):
    """Original-offset blocks. Atomic fences/math stay intact for typed splitting."""
    lines=list(re.finditer(r'[^\n]*(?:\n|$)',text))
    start=None; fence=None; math_end=None; table=False
    for m in lines:
        if m.start()==m.end(): continue
        line=m.group(); stripped=line.strip()
        f=re.match(r'^\s*(`{3,}|~{3,})',line)
        if fence:
            if f and f.group(1)[0]==fence[0] and len(f.group(1))>=fence[1]:
                yield start,m.end(),'code'; start=None; fence=None
            continue
        if math_end:
            if stripped.endswith(math_end):
                yield start,m.end(),'formula'; start=None; math_end=None
            continue
        if f:
            if start is not None: yield start,m.start(),'table' if table else 'prose'
            start=m.start(); table=False; fence=(f.group(1)[0],len(f.group(1))); continue
        if stripped.startswith(('$$',r'\[')):
            if start is not None: yield start,m.start(),'table' if table else 'prose'
            start=m.start(); table=False; end='$$' if stripped.startswith('$$') else r'\]'
            if len(stripped)>2 and stripped.endswith(end):
                yield start,m.end(),'formula'; start=None
            else: math_end=end
            continue
        is_table=stripped.startswith('|') and stripped.endswith('|')
        if not stripped:
            if start is not None: yield start,m.start(),'table' if table else 'prose'
            start=None; table=False; continue
        if start is None: start=m.start(); table=is_table; continue
        if is_table!=table or (not table and (_LABEL.match(line) or (split_lists and _LIST_START.match(line)))):
            yield start,m.start(),'table' if table else 'prose'; start=m.start(); table=is_table
    if start is not None: yield start,len(text),'code' if fence else 'formula' if math_end else 'table' if table else 'prose'


_IMPLICIT_SECTION = re.compile(r'(?i)^\s*(?:第[一二三四五六七八九十百\d]+[章节篇]|§+\s*\d+|chapter\s+\d+|section\s+\d+|\d+(?:\.\d+){1,4}\s+\S).{0,85}$')


def _coalesce_blocks(text, blocks, mode, maximum):
    """Rejoin extraction line-wrap artifacts, not whole pages by blind length.

    PDFs frequently have a blank line between visual lines of the SAME sentence.
    A bare score/pagenumber/symbol is not a knowledge unit. Explicit new topics,
    questions and typed structures remain boundaries. Outline topics intentionally
    can be short; slide bullets normally need their surrounding slide context.
    """
    result=[]
    def tail_complete(t):
        return bool(re.search(r'[。！？；.!?;][”’）)\]】]*\s*$',t))
    def fragment(t):
        t=t.strip()
        return bool(re.fullmatch(r'(?i)[\s\d\-+=*·•/().:：、，,％%a-z]{1,24}',t) or len(t)<9)
    for a,b,kind in blocks:
        raw=text[a:b].strip()
        if not raw: continue
        if not result or result[-1][2]!=kind or kind!='prose':
            result.append((a,b,kind)); continue
        pa,pb,_=result[-1]; prev=text[pa:pb].strip(); joined=text[pa:b]
        budget=_budget(joined,maximum,mode)
        explicit=bool(_LABEL.match(raw) or _IMPLICIT_SECTION.fullmatch(raw))
        same_item=not explicit and (fragment(raw) or fragment(prev) or not tail_complete(prev))
        if mode=='outline':
            # Preserve standalone named concepts, but reunite dangling task labels
            # and wrapped/continuation fragments instead of indexing a bare label.
            application=bool(re.match(r'(?i)^\s*(?:应用题|综合题|编程大题|programming task)\s*[:：]',prev))
            next_topic=bool(re.match(r'^\s*(?:代码填空|程序填空|解答题|大题|应用题|选择题|判断题|填空题|综合题)\s*[:：]',raw))
            merge=not explicit and not next_topic and (application or fragment(raw) and not re.search(r'[\u3400-\u9fffA-Za-z]{3,}',raw) or re.fullmatch(r'.{1,22}[：:]',prev) or (len(prev)<8 and not tail_complete(prev) and len(raw)>25))
        elif mode=='slide':
            # A page of related bullets is one context, with genuinely long
            # slides split into thematic child spans below.
            merge=not explicit and (same_item or len(prev)<180 or len(raw)<55)
        elif mode=='lab':
            merge=not explicit and (same_item or len(prev)<105 or len(raw)<45)
        else:
            merge=not explicit and (same_item or len(prev)<130 or len(raw)<55)
        if merge and len(joined)<=budget:
            result[-1]=(pa,b,kind)
        else:
            result.append((a,b,kind))
    return result


def _split_bounded(text, budget, *, code=False):
    """Prefer real boundaries; only a long indivisible passage uses lexical cuts.

    Formula/image tokens are never cut, even if they exceed the normal budget.
    Large fenced code is split by declaration/line, not retained as one giant span.
    """
    protected=sorted([(m.start(),m.end()) for m in _FORMULA.finditer(text)]+[(m.start(),m.end()) for m in _INLINE.finditer(text)])
    merged=[]
    for a,b in protected:
        if merged and a<merged[-1][1]: merged[-1]=(merged[-1][0],max(b,merged[-1][1]))
        else: merged.append((a,b))
    protected=merged
    # No quadratic scan over every protected token on code/data dumps.
    import bisect
    starts=[x[0] for x in protected]
    def containing(x):
        i=bisect.bisect_right(starts,x)-1
        return protected[i] if i>=0 and protected[i][0]<x<protected[i][1] else None
    start=0
    while start<len(text):
        limit=min(len(text),start+budget)
        if limit==len(text): yield start,limit; break
        hit=containing(limit)
        if hit: cut=hit[0] if hit[0]>start else hit[1]
        else:
            lo=start+max(1,budget//3)
            # Newlines and real sentence ends outrank whitespace; code uses line/record boundaries.
            candidates=list(re.finditer(r'\n|[,;]' if code else r'\n\n|\n|[。！？；]|(?<=[.!?;])\s',text[lo:limit]))
            cut=lo+candidates[-1].end() if candidates else max(text.rfind(' ',lo,limit)+1,limit if text.rfind(' ',lo,limit)<0 else start+1)
            hit=containing(cut)
            if hit: cut=hit[0] if hit[0]>start else hit[1]
        if cut<=start: cut=limit
        yield start,cut; start=cut


def _budget(text, maximum, kind):
    # Tokenizer-independent conservative envelope, length is only a backstop.
    # Chinese/ASCII mixed material is bounded more tightly than prose in English.
    base={'question':520,'answer':480,'outline':300,'lab':420,'slide':420,'code':440,'table':420,'formula':maximum,'passage':460}.get(kind,460)
    sample=text[:2048]; cjk=sum('\u3400'<=x<='\u9fff' for x in sample)
    if cjk < len(sample)*.12 and kind not in {'code','table','formula'}: base=int(base*1.45)
    return min(maximum,base)


def _exam_units(text, explicit_question):
    """Question spans, including options and continuations, are a parent first.

    Inferred labels only describe visible numbering; no missing question or answer is generated.
    """
    cuts=[]; section=''; in_choice=False; offset=0; fence=None
    for line in text.splitlines(keepends=True):
        f=re.match(r'^\s*(`{3,}|~{3,})',line)
        if f:
            marker=f.group(1)
            if fence is None: fence=marker
            elif marker[0]==fence[0] and len(marker)>=len(fence): fence=None
            offset+=len(line); continue
        if fence: offset+=len(line); continue
        if _Q_SECTION.match(line):
            section=next((label for label,pat in (('choice',r'选择题|choice|select the correct'),('fill',r'填空题|blanks'),('judgment',r'判断题|true or false'),('short',r'简答题'),('calculation',r'计算题'),('application',r'应用题'),('solution',r'解答题'),('code',r'编程题')) if re.search(pat,line,re.I)),'section'); in_choice=section in {'choice','fill','judgment'}
            cuts.append((offset,None))
        else:
            match=_Q_START.match(line)
            if match and (match.group(2) is None or in_choice) and not explicit_question:
                num=next(x for x in match.groups() if x is not None)
                cuts.append((offset,f'{section + "-" if section else ""}q{num}'))
        offset+=len(line)
    boundaries={0:explicit_question}
    if not explicit_question:
        boundaries.update(cuts)
    positions=sorted(boundaries)
    return [(a,b,boundaries[a]) for a,b in zip(positions,positions[1:]+[len(text)]) if a<b]


def _document_mode(source, text):
    role=source.get('document_role',''); title=source.get('source_title','')
    if role=='review_outline' or re.search(r'回忆版|回忆整理|考试回忆|复习提纲|考纲',title): return 'outline'
    if role in {'past_exam','practice_exam','past_exam_answer'} or re.search(r'试卷|真题|期末试题|考试题|往年题|exam(?:ination)?[^a-z]|exam$|test paper',title,re.I): return 'exam'
    if re.search(r'实验|实训|laboratory|experiment',title,re.I): return 'lab'
    if role=='lecture_slides' or source.get('locator_type')=='slide': return 'slide'
    return 'passage'


def _chunk_document_v2(*, parsed, source, markdown_path, knowledge_root, max_chunk_chars, preview=False, tokenizer=None):
    from .corpus_builder import _extract_assets, _is_image_preview_document, _is_atomic_block
    if preview and _is_image_preview_document(parsed): return []
    body=parsed.body; out=[]; sid=source['source_id']; mode=_document_mode(source,body); regions=list(_regions(body,source))
    def emit(a,b,ctx,parent,question,kind,role):
        raw=body[a:b]; left=len(raw)-len(raw.lstrip()); right=len(raw.rstrip())
        if left>=right: return
        a+=left; b=a+(right-left); raw=body[a:b]
        page,slide,_,headings=ctx
        if tokenizer is not None:
            prefix='\n'.join(str(v) for v in (source['source_title'],*headings,question) if v)
            def count(value): return len(tokenizer.encode(prefix+'\n'+value).ids)
            tokens=count(raw)
            if tokens>512 and not (_is_atomic_block(raw) and kind=='formula'):
                room=max(32,512-count('')); limit=max(1,min(len(raw)-1,int(len(raw)*room/max(tokens,1)*.82)))
                ranges=list(_split_bounded(raw,limit,code=kind in {'code','table'}))
                if len(ranges)>1:
                    for x,y in ranges: emit(a+x,a+y,ctx,parent,question,kind,role)
                    return
                # An indivisible source token is preserved instead of silently cut.
        locator='page' if page is not None else 'slide' if slide is not None else 'heading'
        # Use the most recent source marker; the direct scanner never fabricates page numbers.
        number=page if page is not None else slide
        out.append({'chunk_id':f'{sid}:r{a}-{b}', 'source_id':sid,'source_title':source['source_title'],
            'course_id':source['course_id'],'text':raw,'assets':_extract_assets(raw,markdown_path,knowledge_root),
            'heading_path':list(headings),'locator_type':locator,'locator_start':number,'locator_end':number,
            'question_id':question,'span_start':a,'span_end':b,'parent_id':parent,'evidence_ids':[],
            'kind':kind,'role':role})
    for start,end,ctx,title_only in regions:
        text=body[start:end]
        if not text.strip(): continue
        explicit=ctx[2]
        if title_only:
            emit(start,end,ctx,f'{sid}:parent:{start}',explicit,'slide' if ctx[1] else 'passage','other'); continue
        actual_mode='slide' if mode=='passage' and ctx[1] is not None else mode
        if actual_mode=='exam' or explicit:
            # Keep stem, options, figures and subquestions within a parent. Small questions are not shredded.
            units=_exam_units(text,explicit)
            for a,b,qid in units:
                content=text[a:b]; parent=f'{sid}:explicit:{explicit}' if explicit else f'{sid}:exam:{start+a}'
                role='answer' if source.get('document_role')=='past_exam_answer' else ('question' if qid or explicit else _role(content,source))
                k='answer' if role=='answer' else 'question' if role=='question' else 'passage'
                # Separate explicitly marked inline answer from question, preserving parent and traceable text.
                marker = re.compile(r'(?im)^[ \t]*(?:\*\*)?(?:答案|参考答案|解答|解|解析|证|answer|solution)(?:\*\*)?[ \t]*[:：]')
                labels = [m.start() for m in marker.finditer(content)]
                if labels and not content[:labels[0]].strip():
                    role = k = 'answer'
                    labels.pop(0)
                positions=[0]+labels+[len(content)]
                for z,(x,y) in enumerate(zip(positions,positions[1:])):
                    part=content[x:y]; r='answer' if z else role; kind='answer' if z else k
                    for l,h in _split_bounded(part,_budget(part,max_chunk_chars,kind)):
                        emit(start+a+x+l,start+a+x+h,ctx,parent,qid,kind,r)
            continue
        # Prose/outline/slide/lab are not treated as exam documents. Paragraphs and list items are first-class units.
        blocks=_coalesce_blocks(text,list(_paragraphs(text,split_lists=actual_mode in {'outline','slide','lab'})),actual_mode,max_chunk_chars)
        application_parent=None
        for i,(a,b,block_kind) in enumerate(blocks):
            piece=text[a:b];
            if actual_mode=='outline':
                if re.match(r'(?i)^\s*(?:应用题|综合题|编程大题|programming task)\s*[:：]',piece):
                    application_parent=f'{sid}:application:{start+a}'
                elif re.match(r'^\s*(?:代码填空|程序填空|解答题|大题|选择题|判断题|填空题)\s*[:：]',piece):
                    application_parent=None
            kind=block_kind if block_kind!='prose' else actual_mode
            role=_role(piece,source)
            if kind=='outline': role='outline'
            elif kind=='code': role='code'
            elif kind=='formula': role='formula'
            elif role=='question' and actual_mode not in {'exam'}: role='other'
            parent=application_parent or (f'{sid}:section:{start}' if actual_mode in {'slide','lab'} else f'{sid}:block:{start+a}')
            if block_kind=='formula' and _is_atomic_block(piece):
                emit(start+a,start+b,ctx,parent,None,kind,role); continue
            # Exact table rows and code declarations guide boundaries. Large blocks are broken into bounded searchable children.
            cuts=[0,len(piece)]
            if block_kind=='code': cuts=sorted(set(cuts+[m.start() for m in _CODE_DECL.finditer(piece)]))
            elif block_kind=='table': cuts=sorted(set(cuts+[m.end() for m in re.finditer(r'\n',piece)]))
            # In tables, group nearby rows instead of flooding the index with every short cell.
            if block_kind=='table': cuts=[0,len(piece)]
            for x,y in zip(cuts,cuts[1:]):
                part=piece[x:y]
                if not part.strip(): continue
                for l,h in _split_bounded(part,_budget(part,max_chunk_chars,kind),code=block_kind in {'code','table'}):
                    child_parent=f'{sid}:code:{start+a+x}' if block_kind=='code' else parent
                    emit(start+a+x+l,start+a+x+h,ctx,child_parent,None,kind,role)
    out.sort(key=lambda c:c['span_start'])
    # Verify exact reconstruction of every recognized content region (only whitespace may be trimmed).
    j=0
    for a,b,_,_ in regions:
        pos=a
        while j<len(out) and out[j]['span_start']<b:
            c=out[j]
            if c['span_start']<pos or c['span_end']>b or body[pos:c['span_start']].strip():
                raise ValueError(f'non-lossless source segmentation at {pos}')
            pos=c['span_end']; j+=1
        if body[pos:b].strip(): raise ValueError(f'uncovered source text at {pos}')
    if j!=len(out): raise ValueError('orphan source span')
    if not out and body.strip():
        raise ValueError('direct source parser produced no searchable units')
    return out



def chunk_document(*, parsed, source, markdown_path, knowledge_root, max_chunk_chars, preview=False, tokenizer=None):
    """Current extractive structure builder; v2 remains available for audits."""
    from .structure_v3 import chunk_document as build_v3
    return build_v3(parsed=parsed, source=source, markdown_path=markdown_path,
                    knowledge_root=knowledge_root, max_chunk_chars=max_chunk_chars,
                    preview=preview, tokenizer=tokenizer)


_GENERIC_CONCEPT = re.compile(
    r"(?i)^(?:定义|定理|引理|例题|例子|证明|证明模板|题目|答案|解答|解析|解|"
    r"注意|说明|总结|小结|目标|结论|练习|习题|参考|课程概览|课程简介|目录|封面|教材封面|老粉福利|"
    r"教材信息|教师信息|课程安排|实验教学|课程考核|考试说明|选择题|填空题|判断题|计算题|公式|方法|步骤|内容|结果|补充|引言|背景|效率|核心思想|目标点|大题|精度要求|"
    r"problem|exercise|answer|solution|definition|example|proof|summary|contents|warning|public|private|static|initial|case|第[一二三四五六七八九十\d]+部分)(?:\s*\d+)?$"
)


_TECHNICAL_LABEL = re.compile(
    r"(?:算法|矩阵|向量|方程|函数|定理|引理|命题|原理|公式|误差|误差限|有效数字|级数|收敛性|"
    r"协议|模型|结构|机制|过程|操作|体系|关系|控制|网络|集合|概率|分布|编程|"
    r"指针|进程|线程|死锁|编码|变换|排序|查找|背包|队列|链表|树|图论|"
    r"迭代|插值|拟合|差分|数值|条件数|范数|变量|参数|系数|距离|密度|熵|梯度|损失|"
    r"数据库|缓存|信号|电路|电压|电流|频率|频谱|波形|电阻|电容|电感|端口|地址|窗口|吞吐率|容量|"
    r"原则|制度|理论|思想|政策|价值观|规律|性质|方法论|社会|经济|法律|责任|"
    r"类型|特征|状态|概念|定义|性质|分类|策略|技术|设计|分析)$"
)

def _clean_concept(name):
    return re.sub(r"^[no]\s+(?=[\u3400-\u9fff])","",name.strip(" *#：:")).strip()

def _strong_label(name):
    return bool(_TECHNICAL_LABEL.search(name) or re.fullmatch(r"[A-Z][A-Z0-9+#.-]{1,10}",name))


def _valid_concept(name):
    if not isinstance(name,str):return False
    name=_clean_concept(name)
    return (2<=len(name)<=48 and not _GENERIC_CONCEPT.fullmatch(name)
            and not re.search(r"[?？!！。；;@]|https?://|^(?:请|试|计算|求解|回答|说明|显然|上述|上述的|因此|那么|由此|再由|代入|同样|例如|根据)\s*|^\d+$|(?:如下|如下图|如下式|等价于|依次为|称为|的一个|的所有|所需|如下结论|的概念是)",name)
            and bool(re.search(r"[\u3400-\u9fffA-Za-z]{2,}",name)))


def _terms(chunk):
    text = chunk.get('text', '')
    result = {}
    def add(name, alias=None):
        name=_clean_concept(name)
        if _valid_concept(name):
            entry=result.setdefault(name,set())
            if alias and _valid_concept(alias):entry.add(alias.strip())
    # Names in literal section headings are preferred over numbered prose.
    for title in chunk.get('heading_path', [])[1:][-3:]:
        title = re.sub(r'^\s*(?:\d+(?:\.\d+)*|第[一二三四五六七八九十\d]+[章节]|[一二三四五六七八九十]+[、．.])\s*[.、:：]?\s*', '', title).strip()
        add(title)
    # Explicitly labelled/bold terms in notes, slides or definitions. Ignore
    # administrative fields and question sentences rather than invent terms.
    for m in re.finditer(r'(?m)^\s*(?:[-*+]\s+)?(\*\*)?([\u3400-\u9fffA-Za-z][\u3400-\u9fffA-Za-z0-9 +_.-]{1,27})(?:\*\*)?\s*[:：]',text):
        name=_clean_concept(m.group(2))
        if (_strong_label(name) or m.group(1)) and not re.search(r'(?i)电话|邮箱|联系人|姓名|学号|班级|教师|联系方式|群号|地址|notice|student|name|email',name):
            add(name)
    # Extract only explicit terms and bilingual parentheticals. These are
    # lookup aids anchored to the original slice, not generated facts.
    for m in re.finditer(r'(?:^|[，。；：;:、\n])\s*([\u3400-\u9fff]{2,12})\s*[（(]([A-Za-z][A-Za-z -]{2,45})[）)]', text):
        add(m.group(1),m.group(2).strip())
    for m in re.finditer(r'(?m)称为\s*(?:\*\*)?([\u3400-\u9fffA-Za-z][\u3400-\u9fffA-Za-z0-9 +_.-]{1,23})(?:\*\*)?(?=[，。；、（(\n])',text):
        name=m.group(1).strip()
        if (_strong_label(name) or (len(name)<=12 and re.fullmatch(r'[\u3400-\u9fff]+',name))) and not re.search(r'因此|因为|如果|的是|的一个|的所有|如下',name):add(name)
    return result

def _question_key(chunk):
    value = chunk.get('question_id')
    if not isinstance(value, str) or not value.strip():
        return None
    value = value.strip()
    prefix = str(chunk.get('source_id', ''))
    for separator in (':', '/', '#', '-'):
        if prefix and value.startswith(prefix + separator):
            value = value[len(prefix) + 1:]
            break
    return value.casefold()


def _question_type(chunk):
    context = ' '.join(chunk.get('heading_path', [])) + ' ' + chunk.get('text', '')[:180]
    for name, pattern in (('choice', r'(?i)选择题|select\s+the\s+correct|multiple.choice'),
                          ('fill', r'(?i)填空题|fill\s+in\s+the\s+blanks'),
                          ('application', r'(?i)应用题|application\s+of\s+data')):
        if re.search(pattern, context):
            return name
    return None


def build_study_index(course_id, chunks, sources):
    source_map = {s['source_id']: s for s in sources}
    parents = defaultdict(list)
    metadata = {key: defaultdict(list) for key in ('year', 'kind', 'role', 'source_id')}
    concepts = {}
    for chunk in chunks:
        cid = chunk['chunk_id']
        chunk['evidence_ids'] = []  # Incremental reuse must not retain stale links.
        parents[chunk['parent_id']].append(cid)
        source = source_map.get(chunk['source_id'], {})
        for key, value in (('year', source.get('year')), ('kind', chunk.get('kind')), ('role', chunk.get('role')), ('source_id', chunk['source_id'])):
            if value is not None:
                metadata[key][str(value)].append(cid)
        for name, aliases in _terms(chunk).items():
            entry = concepts.setdefault(name, {'aliases': set(), 'broader': set(), 'related': set(), 'chunk_ids': []})
            entry['aliases'].update(aliases)
            entry['chunk_ids'].append(cid)
        # Course-scoped controlled terms are recognized only when actually
        # present, and aliases never create supporting evidence themselves.
        for name, aliases in _COURSE_ALIASES.get(course_id, {}).items():
            terms = (name, *aliases)
            if any(re.search(r'(?<![A-Za-z0-9_])' + re.escape(t) + r'(?![A-Za-z0-9_])', chunk.get('text', ''), re.I) for t in terms):
                entry = concepts.setdefault(name, {'aliases': set(), 'broader': set(), 'related': set(), 'chunk_ids': []})
                entry['aliases'].update(aliases)
                if cid not in entry['chunk_ids']:
                    entry['chunk_ids'].append(cid)
        headings = [re.sub(r'^\s*(?:\d+(?:\.\d+)*|第[一二三四五六七八九十\d]+[章节])\s*[.、:：]?\s*', '', h).strip() for h in chunk.get('heading_path', [])[1:]]
        for ancestor, child in zip(headings, headings[1:]):
            if child in concepts and ancestor in concepts and child != ancestor:
                concepts[child]['broader'].add(ancestor)
    # Add occurrences in other passages of the same course. A concept index
    # points to actual chunks; it does not assert their contents are answers.
    terms = defaultdict(set)
    for name, entry in concepts.items():
        for term in (name, *entry['aliases']):
            if len(term) >= 2:
                terms[term.casefold()].add(name)
    matcher = re.compile('|'.join(re.escape(term) for term in sorted(terms, key=len, reverse=True)), re.I) if terms else None
    if matcher:
        for chunk in chunks:
            text = chunk.get('text', '')
            found = set()
            for match in matcher.finditer(text):
                term = match.group().casefold()
                # Do not identify short ASCII terms inside identifiers.
                if term[0].isascii() and term[0].isalnum():
                    before = text[match.start()-1:match.start()]
                    after = text[match.end():match.end()+1]
                    if (before and (before.isascii() and (before.isalnum() or before == '_'))) or (after and (after.isascii() and (after.isalnum() or after == '_'))):
                        continue
                found.update(terms.get(term, ()))
            for name in found:
                if chunk['chunk_id'] not in concepts[name]['chunk_ids']:
                    concepts[name]['chunk_ids'].append(chunk['chunk_id'])
    # A bounded co-occurrence relationship means same section, not hierarchy
    # or evidential equivalence.
    sections = defaultdict(set)
    chunk_concepts = defaultdict(set)
    for name, entry in concepts.items():
        for cid in entry['chunk_ids']:
            chunk_concepts[cid].add(name)
    for chunk in chunks:
        path = tuple(chunk.get('heading_path', []))
        if len(path) > 1:
            sections[(chunk['source_id'], path)].update(chunk_concepts[chunk['chunk_id']])
    for names in sections.values():
        if len(names) <= 12:
            for name in names:
                concepts[name]['related'].update(sorted(names - {name})[:8])
    by_id = {c['chunk_id']: c for c in chunks}
    for members in parents.values():
        for i, cid in enumerate(members):
            # Adjacent material carries shared context without quadratic links.
            by_id[cid]['evidence_ids'] = members[max(0, i-1):i] + members[i+1:i+2]
        # Long same-unit children are separately citable but a late answer
        # or proof step can still reopen its actual initial question/theorem.
        # At most one stem and one solution anchor supplements adjacency.
        if len(members)>1:
            first=members[0]
            stem=next((cid for cid in members if by_id[cid].get("role")=="question"),None)
            solution=next((cid for cid in members if by_id[cid].get("role")=="answer"),None)
            for cid in members:
                row=by_id[cid]
                for anchor in (stem or first,solution):
                    if anchor and anchor!=cid and anchor not in row["evidence_ids"]:
                        row["evidence_ids"].append(anchor)
    # Adjacent slides under the same nonempty section can be traversed, while
    # avoiding links across unrelated slide decks or section boundaries.
    for left, right in zip(chunks, chunks[1:]):
        if (left.get('source_id') == right.get('source_id') and left.get('locator_type') == right.get('locator_type') == 'slide'
                and left.get('heading_path') == right.get('heading_path') and len(left.get('heading_path', [])) > 1
                and isinstance(left.get('locator_end'), int) and right.get('locator_start') == left['locator_end'] + 1):
            left['evidence_ids'].append(right['chunk_id'])
            right['evidence_ids'].append(left['chunk_id'])
    # A formula retains adjacent original explanatory context; table children
    # point to the first segment carrying its header. All remain separately citable.
    for members in parents.values():
        if len(members)>1 and by_id[members[0]].get('kind')=='table':
            for cid in members[1:]:
                by_id[cid]['evidence_ids'].append(members[0])
    for left,right in zip(chunks,chunks[1:]):
        if left['source_id']!=right['source_id'] or left['heading_path']!=right['heading_path']:
            continue
        if 'formula' in {left.get('kind'),right.get('kind')} and left['span_end']<=right['span_start']<=left['span_end']+8:
            left['evidence_ids'].append(right['chunk_id']); right['evidence_ids'].append(left['chunk_id'])
    # Resolve explicit prerequisites within the same source and section.
    # Keep at most one recent task and prerequisite, and never cross sources.
    section_context = defaultdict(dict)
    for chunk in chunks:
        key = (chunk['source_id'], tuple(chunk.get('heading_path', [])))
        context = section_context[key]
        text = chunk.get('text', '')
        if chunk.get('kind') == 'lab':
            if re.search(r'(?i)实验目的|实验任务|实验要求|objective', text):
                context['task'] = chunk['chunk_id']
            if re.search(r'(?i)实验原理|实验环境|前置条件|prerequisite', text):
                context['prerequisite'] = chunk['chunk_id']
            if re.search(r'(?i)实验步骤|步骤|step\s+\d+', text):
                chunk['evidence_ids'].extend(context[k] for k in ('task', 'prerequisite') if k in context and context[k] != chunk['chunk_id'])
        if chunk.get('role') == 'definition' or re.search(r'(?i)变量[：:]|where\s+\w+\s+(?:is|denotes)', text):
            context['definition'] = chunk['chunk_id']
        if chunk.get('kind') == 'formula' and context.get('definition') != chunk['chunk_id']:
            if context.get('definition'):
                chunk['evidence_ids'].append(context['definition'])
        chunk['evidence_ids'] = list(dict.fromkeys(chunk['evidence_ids']))
    # Pair only explicit identical question locators, year and paper variant,
    # with exactly one question and answer source on each side.
    pairs = defaultdict(lambda: defaultdict(set))
    for c in chunks:
        src = source_map.get(c['source_id'], {})
        title = str(src.get('source_title', ''))
        paper = re.search(r'(?i)(?:试卷|paper|卷|[- ])\s*([AB])\b|\b([AB])\s*(?:卷|paper)', title)
        question = _question_key(c)
        year = src.get('year')
        if paper and question and year and c['role'] in {'question', 'answer'}:
            variant = (paper.group(1) or paper.group(2)).upper()
            pairs[(str(year), variant, str(question))][c['role']].add(c['source_id'])
    for key, sides in pairs.items():
        if len(sides['question']) != 1 or len(sides['answer']) != 1:
            continue
        qsrc, asrc = next(iter(sides['question'])), next(iter(sides['answer']))
        matched = [c for c in chunks if c['source_id'] in {qsrc, asrc} and _question_key(c) == key[2] and c['role'] in {'question', 'answer'}]
        if any(len({c['parent_id'] for c in matched if c['source_id'] == source_id}) != 1 for source_id in (qsrc, asrc)):
            continue
        types = {_question_type(c) for c in matched} - {None}
        if len(types) > 1:
            continue
        for c in matched:
            targets = [x['chunk_id'] for x in matched if x['source_id'] != c['source_id'] and x['role'] != c['role']]
            if targets:
                c['evidence_ids'] = sorted(set(c['evidence_ids']) | {targets[0]})
    normalized = {name: {k: sorted(v) if isinstance(v, set) else v for k, v in entry.items()} for name, entry in concepts.items()}
    coverage = {name: dict(Counter(by_id[cid]['role'] for cid in entry['chunk_ids'])) for name, entry in normalized.items()}
    return {'parents': dict(parents), 'concepts': normalized, 'coverage': coverage,
            'metadata': {key: dict(values) for key, values in metadata.items()}}


def validate_study_index(course_id, chunks, study_index):
    errors = []
    if not isinstance(study_index, dict) or set(study_index) != {'parents', 'concepts', 'coverage', 'metadata'}:
        return [f'{course_id}: invalid study index structure']
    by_id = {c.get('chunk_id'): c for c in chunks}
    ids = set(by_id)
    if len(ids) != len(chunks) or None in ids:
        errors.append(f'{course_id}: invalid or duplicate chunk ids')
    for c in chunks:
        cid = c.get('chunk_id')
        start, end = c.get('span_start'), c.get('span_end')
        if c.get('course_id') != course_id or not isinstance(start, int) or not isinstance(end, int) or start < 0 or end <= start or end - start != len(c.get('text', '')):
            errors.append(f'{cid}: invalid source span or course binding')
        links = c.get('evidence_ids')
        if not isinstance(links, list) or cid in links or not set(links) <= ids:
            errors.append(f'{cid}: invalid evidence references')
        if c.get('role') not in ROLES or not isinstance(c.get('kind'), str):
            errors.append(f'{cid}: invalid classification')
    parents = study_index.get('parents')
    if not isinstance(parents, dict):
        return errors + [f'{course_id}: invalid parents']
    covered = []
    for parent, members in parents.items():
        if not isinstance(members, list):
            errors.append(f'{parent}: invalid members')
            continue
        covered.extend(members)
        if any(cid not in by_id or by_id[cid].get('parent_id') != parent for cid in members):
            errors.append(f'{parent}: invalid parent binding')
    if len(covered) != len(ids) or set(covered) != ids:
        errors.append(f'{course_id}: parent coverage mismatch')
    concepts, coverage, metadata = (study_index.get(k) for k in ('concepts', 'coverage', 'metadata'))
    if not all(isinstance(x, dict) for x in (concepts, coverage, metadata)):
        return errors + [f'{course_id}: invalid concept or metadata index']
    if set(concepts) != set(coverage):
        errors.append(f'{course_id}: concept coverage mismatch')
    for name, entry in concepts.items():
        if not isinstance(entry, dict) or not all(isinstance(entry.get(k), list) for k in ('aliases', 'broader', 'related', 'chunk_ids')):
            errors.append(f'{name}: invalid concept')
            continue
        members = entry['chunk_ids']
        if not set(members) <= ids or coverage.get(name) != dict(Counter(by_id[cid]['role'] for cid in members if cid in by_id)):
            errors.append(f'{name}: invalid concept coverage')
    for field in ('year', 'kind', 'role', 'source_id'):
        values = metadata.get(field)
        if not isinstance(values, dict):
            errors.append(f'{course_id}: missing metadata {field}')
            continue
        for value, members in values.items():
            if not isinstance(members, list) or not set(members) <= ids:
                errors.append(f'{field}:{value}: invalid metadata binding')
            elif field != 'year' and any(str(by_id[cid].get(field)) != value for cid in members):
                errors.append(f'{field}:{value}: incorrect metadata binding')
    return errors
