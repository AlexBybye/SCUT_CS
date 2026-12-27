"""Offline, extractive structure and study index for course artifacts.

All spans refer to parsed.body. Derived concepts are lookup aids, never evidence.
"""
from __future__ import annotations

import re
from collections import Counter, defaultdict
from .study_passages import passage_ranges

STRUCTURE_VERSION = 'structure-v1'
ROLES = {'question', 'answer', 'explanation', 'definition', 'example', 'code', 'formula', 'outline', 'other'}
_COURSE_ALIASES = {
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


def _find_span(body, text, cursor):
    # Legacy packing normalizes paragraph whitespace. Matching whitespace
    # flexibly recovers the exact original slice without inventing offsets.
    words = re.split(r'\s+', text.strip())
    if not words or not words[0]:
        raise ValueError('empty chunk cannot be bound to source')
    pattern = r'\s+'.join(re.escape(word) for word in words)
    match = re.search(pattern, body[cursor:])
    if not match:
        raise ValueError('legacy chunk cannot be bound to source text')
    return cursor + match.start(), cursor + match.end()


def _semantic_ranges(text):
    """Split explicitly labelled prose while keeping structured blocks intact."""
    if re.search(r'(?m)^\s*(?:```|~~~|\$\$|\\\[|\\\])', text):
        return [(0, len(text))]
    labels = list(re.finditer(
        r'(?im)^[ \t]*(?:定义|定理|例题|示例|解析|实验目的|实验原理|实验环境|实验步骤|实验任务|步骤\s*[一二三四五六七八九十\d]+|'
        r'definition|theorem|example|explanation|objective|prerequisite|step\s+\d+)\s*[:：.]', text))
    if len(labels) < 2:
        # Split only clearly separated substantial prose paragraphs. Keep
        # image/table/list/short continuation paragraphs with their context.
        blocks = list(re.finditer(r'(?m)^\S[^\n]*(?:\n(?![ \t]*\n)[^\n]+)*', text))
        if len(blocks) < 3 or any(len(m.group().strip()) < 50 or re.search(r'(?m)^\s*(?:!\[|\||[-*+]\s|\d+\.)', m.group()) for m in blocks):
            return [(0, len(text))]
        boundaries = [0] + [m.start() for m in blocks[1:]] + [len(text)]
        return list(zip(boundaries, boundaries[1:]))
    boundaries = [0] + [m.start() for m in labels[1:]] + [len(text)]
    return list(zip(boundaries, boundaries[1:]))


def _code_ranges(text):
    """Recognize only top-level definitions; retain unknown fences whole."""
    fence = re.search(r'(?m)^[ \t]*(```|~~~)([\w+#-]*)[^\n]*\n', text)
    if fence:
        language = fence.group(2).casefold()
        if language not in {'python', 'py', 'c', 'cpp', 'c++', 'java'}:
            return None
        close = re.search(r'(?m)^[ \t]*' + re.escape(fence.group(1)) + r'[ \t]*$', text[fence.end():])
        if not close:
            return None
        region_start, region_end = fence.end(), fence.end() + close.start()
    else:
        region_start, region_end = 0, len(text)
    region = text[region_start:region_end]
    pattern = re.compile(r'(?m)^(?:async\s+def\s+\w+\s*\(|def\s+\w+\s*\(|class\s+\w+\b|(?:public\s+|private\s+|protected\s+|static\s+|final\s+|inline\s+|extern\s+)*(?:[A-Za-z_][\w:<>,*&\[\] ]+\s+)[A-Za-z_]\w*\s*\([^;\n]*\)\s*(?:\{|$))')
    marks = list(pattern.finditer(region))
    if len(marks) < 2:
        return None
    boundaries = [0]
    for mark in marks[1:]:
        at = region_start + mark.start()
        # Attach a contiguous leading comment to its declaration.
        prefix = text[boundaries[-1]:at]
        comment = re.search(r'(?m)(?:^[ \t]*(?://|#|\*).*(?:\n|$))+\s*$', prefix)
        if comment:
            at = boundaries[-1] + comment.start()
        if at > boundaries[-1]:
            boundaries.append(at)
    boundaries.append(len(text))
    return list(zip(boundaries, boundaries[1:]))


def _outline_ranges(text, source):
    if not re.search(r'回忆版|回忆整理|考试回忆|复习提纲', str(source.get('source_title', ''))):
        return [(0, len(text))]
    if re.search(r'(?m)^\s*(?:```|~~~|\$\$|\\\[|\|)', text):
        return [(0, len(text))]
    blocks = list(re.finditer(r'(?m)^\S[^\n]*(?:\n(?![ \t]*\n)[^\n]+)*', text))
    boundaries = []
    pending = None
    for block in blocks:
        body = block.group().strip()
        if re.fullmatch(r'(?:代码填空|程序填空|解答题|大题|应用题)\s*[：:]', body):
            if body.startswith('应用题'):
                boundaries.append(block.start())
                break
            pending = block.start()
        elif len(body) >= 4:
            boundaries.append(pending if pending is not None else block.start())
            pending = None
    if len(boundaries) < 3:
        return [(0, len(text))]
    cuts = [0] + [p for p in boundaries[1:] if p > 0] + [len(text)]
    return list(zip(cuts, cuts[1:]))


def _kind(text, source, original):
    title = str(source.get('source_title', ''))
    if re.search(r'(?im)^\s*(?:```|~~~|(?:async\s+)?def\s+\w+\s*\(|class\s+\w+\b)', text):
        return 'code'
    if re.search(r'(?i)实验|实训|laboratory|experiment', title + ' ' + text[:160]):
        return 'lab'
    if re.search(r'回忆版|回忆整理|考试回忆|复习提纲', title):
        return 'outline'
    if re.search(r'(?m)^\s*(?:\$\$|\\\[)|公式[：:]', text):
        return 'formula'
    if original.get('locator_type') == 'slide':
        return 'slide'
    return 'question' if _role(text, source) == 'question' else ('page' if original.get('locator_type') == 'page' else 'passage')


def _bounded_ranges(text, limit):
    """Prefer paragraph and sentence cuts; preserve atomic structured blocks."""
    if len(text) <= limit:
        return [(0, len(text))]
    # Fences, display math, and tables must remain intact, even if oversize.
    from .corpus_builder import _is_atomic_block
    atomic = re.compile(r'(?ms)^[ \t]*(```[^\n]*\n.*?^[ \t]*```[^\n]*|~~~[^\n]*\n.*?^[ \t]*~~~[^\n]*|\$\$[^\n]*\$\$[ \t]*$|\$\$\s*\n.*?^[ \t]*\$\$[^\n]*|\\\[\s*\n.*?^[ \t]*\\\][^\n]*|(?:\|[^\n]*\n)+\|[^\n]*)')
    protected = [(m.start(), m.end(), True) for m in atomic.finditer(text) if _is_atomic_block(m.group())]
    # These tokens cannot be split even though they do not qualify as
    # oversized atomic blocks in the builder contract.
    inline = re.compile(r'!\[[^\]\n]*\]\([^\n)]*\)|(?<!\\)(?<!\$)\$(?!\$)(?:\\.|[^$\n])+?(?<!\\)\$(?!\$)|\\\([^\n]*?\\\)')
    protected.extend((m.start(), m.end(), _is_atomic_block(m.group())) for m in inline.finditer(text)
                     if not any(a <= m.start() and m.end() <= b for a, b, _ in protected))
    protected.sort()
    result = []
    start = 0
    while start < len(text):
        tentative = min(len(text), start + limit)
        if tentative == len(text):
            result.append((start, tentative))
            break
        inside = next(((a, b, atomic_block) for a, b, atomic_block in protected if a < tentative < b), None)
        if inside:
            a, b, atomic_block = inside
            if a <= start and b - start > limit and not atomic_block:
                raise ValueError('inline image or formula exceeds chunk limit')
            cut = a if a > start else b
        else:
            candidates = [text.rfind(delim, start + limit // 2, tentative) for delim in ('\n\n', '\n', '。', '；', '. ', ' ')]
            cut = max(candidates)
            if cut <= start:
                cut = tentative
            else:
                cut += 1
        inside_cut = next(((a, b, atom) for a, b, atom in protected if a < cut < b), None)
        if inside_cut:
            a, b, atom = inside_cut
            if a <= start and b - start > limit and not atom:
                raise ValueError('inline image or formula exceeds chunk limit')
            cut = a if a > start else b
        result.append((start, cut))
        start = cut
    return result


def chunk_document(*, parsed, source, markdown_path, knowledge_root, max_chunk_chars, preview=False, legacy):
    body = parsed.body
    old = legacy(parsed=parsed, source=source, markdown_path=markdown_path,
                 knowledge_root=knowledge_root, max_chunk_chars=max(len(body) + 1, max_chunk_chars), preview=preview)
    # Import only at call time: corpus_builder owns the validated asset rules.
    from .corpus_builder import _extract_assets
    output = []
    cursor = 0
    for original in old:
        start, end = _find_span(body, original['text'], cursor)
        cursor = end
        exact = body[start:end]
        ranges = passage_ranges(exact)
        semantic = len(ranges) == 1
        code = False
        if semantic:
            code_ranges = _code_ranges(exact)
            if code_ranges and re.search(r'(?m)^[ \t]*(?:```|~~~)', exact) and any(b-a > max_chunk_chars for a, b in code_ranges):
                # Keep a long complete fence atomic instead of creating an
                # unclosed oversized fragment the builder cannot accept.
                code_ranges = None
            if code_ranges:
                ranges, code = code_ranges, True
            else:
                ranges = _outline_ranges(exact, source)
                if len(ranges) > 1:
                    semantic = False
                else:
                    ranges = _semantic_ranges(exact)
        base_id = original['chunk_id']
        # A numbered group with multiple questions consists of independent
        # passages; an explicit locator question joins its legacy fragments.
        locator_question = original.get('question_id')
        shared = f"{original['source_id']}:question:{locator_question}" if locator_question else None
        pieces = []
        for group, (a, b) in enumerate(ranges):
            limited = _bounded_ranges(exact[a:b], max_chunk_chars)
            for x, y in limited:
                pieces.append((group, a + x, a + y))
        for index, (group, a, b) in enumerate(pieces):
            raw = exact[a:b]
            left = len(raw) - len(raw.lstrip())
            right = len(raw.rstrip())
            if left >= right:
                continue
            chunk = dict(original)
            chunk['chunk_id'] = base_id if len(pieces) == 1 else f'{base_id}:p{index + 1:02d}'
            chunk['text'] = raw[left:right]
            chunk['assets'] = _extract_assets(chunk['text'], markdown_path, knowledge_root)
            chunk['span_start'], chunk['span_end'] = start + a + left, start + a + right
            if not semantic and group > 0:
                chunk['question_id'] = None
            chunk['parent_id'] = (shared if group == 0 else None) or (f'{base_id}:semantic' if semantic else f'{base_id}:group{group + 1:02d}')
            chunk['evidence_ids'] = []
            chunk['role'] = _role(chunk['text'], source)
            chunk['kind'] = 'code' if code else _kind(chunk['text'], source, original)
            output.append(chunk)
    # Legacy emit discards headings, so a slide containing only a heading has
    # no retrievable chunk at all. Preserve its actual title and slide number.
    if not (preview and not old):
        slides = list(re.finditer(r'(?im)^[ \t]*<!--[ \t]*slide:[ \t]*(\d+)[ \t]*-->[ \t]*$', body))
        for i, slide in enumerate(slides):
            stop = slides[i + 1].start() if i + 1 < len(slides) else len(body)
            section = body[slide.end():stop]
            headings = list(re.finditer(r'(?m)^[ \t]*#{1,6}[ \t]+([^\n]+?)[ \t]*$', section))
            if len(headings) != 1 or (section[:headings[0].start()] + section[headings[0].end():]).strip():
                continue
            heading = headings[0]
            title = heading.group(1).strip()
            if not title or re.fullmatch(r'(?i)(?:\d+(?:\s*[/／]\s*\d+)?|第\s*\d+\s*页|标题|title|单击此处添加标题)', title):
                continue
            start = slide.end() + heading.start(1)
            end = start + len(title)
            number = int(slide.group(1))
            chunk_id = f"{source['source_id']}:s{number}:title"
            heading_path = [source['source_title']]
            if title != source['source_title']:
                heading_path.append(title)
            output.append({
                'assets': [], 'chunk_id': chunk_id, 'course_id': source['course_id'],
                'heading_path': heading_path, 'locator_end': number,
                'locator_start': number, 'locator_type': 'slide', 'question_id': None,
                'source_id': source['source_id'], 'source_title': source['source_title'],
                'text': title, 'span_start': start, 'span_end': end,
                'parent_id': chunk_id, 'evidence_ids': [], 'kind': 'slide', 'role': 'other',
            })
    output.sort(key=lambda chunk: chunk['span_start'])
    return output


def _terms(chunk):
    text = chunk.get('text', '')
    result = {}
    # A lone document title is usually bibliographic, not a concept.
    for title in chunk.get('heading_path', [])[1:][-3:]:
        title = re.sub(r'^\s*(?:\d+(?:\.\d+)*|第[一二三四五六七八九十\d]+[章节])\s*[.、:：]?\s*', '', title).strip()
        if 2 <= len(title) <= 48:
            result.setdefault(title, set())
    # Extract explicit terms and bilingual parentheticals, avoiding generic
    # prose fragments and interpreting neither definitions nor aliases as facts.
    for m in re.finditer(r'([\u3400-\u9fff]{2,12})\s*[（(]([A-Za-z][A-Za-z -]{2,45})[）)]', text):
        result.setdefault(m.group(1), set()).add(m.group(2).strip())
    for m in re.finditer(r'(?m)^\s*(?:定义|术语|概念)[：:]\s*([\u3400-\u9fffA-Za-z][\u3400-\u9fffA-Za-z0-9 -]{1,25})', text):
        result.setdefault(m.group(1).strip(), set())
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
    # Adjacent slides under the same nonempty section can be traversed, while
    # avoiding links across unrelated slide decks or section boundaries.
    for left, right in zip(chunks, chunks[1:]):
        if (left.get('source_id') == right.get('source_id') and left.get('locator_type') == right.get('locator_type') == 'slide'
                and left.get('heading_path') == right.get('heading_path') and len(left.get('heading_path', [])) > 1
                and isinstance(left.get('locator_end'), int) and right.get('locator_start') == left['locator_end'] + 1):
            left['evidence_ids'].append(right['chunk_id'])
            right['evidence_ids'].append(left['chunk_id'])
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
