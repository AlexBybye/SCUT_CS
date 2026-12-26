"""Conservative, reversible passage boundaries for mixed study material."""
from __future__ import annotations

import re


def passage_ranges(text: str) -> list[tuple[int, int]]:
    """Partition recognized question groups or recall outlines without changing text.

    Every character belongs to exactly one range. Ambiguous material remains whole.
    """
    whole = [(0, len(text))]
    # Unclosed fences/math and structured material make boundaries ambiguous. A
    # false negative is preferable to separating an exercise from its diagram.
    if re.search(r'(?m)^\s*(?:```|~~~|\$\$|\\\[|\\\])', text):
        return whole

    # Converted exams often repeat "1." for every fill-in question.
    fill = re.search(r'(?im)fill\s+in\s+the\s+blanks|填空题', text)
    if fill and fill.start() < 300:
        after = text[fill.end():]
        section_end = re.search(r'(?im)^[ \t]*(?:\*\*)?(?:III|IV|V)\s*[.、 ]', after)
        limit = fill.end() + (section_end.start() if section_end else len(after))
        items = list(re.finditer(r'(?m)^[ \t]*1\.[ \t]*(?=\S)', text[fill.end():limit]))
        if len(items) >= 2 and all(re.search(r'_{3,}|＿{3,}', text[fill.end()+m.start():fill.end()+(items[i+1].start() if i+1 < len(items) else limit-fill.end())]) for i, m in enumerate(items)):
            cuts = [0] + [fill.end() + m.start() for m in items[1:]]
            if limit < len(text):
                cuts.append(limit)
            return list(zip(cuts, cuts[1:] + [len(text)]))

    # Top-level consecutive numbered questions contain any parenthesized
    # subquestions, so split at their own numbers, not at (1), (2), ... .
    main = list(re.finditer(r'(?m)^[ \t]*(\d+)\.[ \t]*(?=\S)', text))
    for i, mark in enumerate(main[:-1]):
        following = main[i + 1]
        if (int(following.group(1)) == int(mark.group(1)) + 1
                and re.search(r'(?m)^[ \t]*[（(]1[）)]', text[mark.start():following.start()])
                and not re.search(r'(?m)^[ \t]*[（(]\d+[）)]', text[:mark.start()])):
            cuts = [0, mark.start(), following.start(), len(text)]
            cuts = sorted(set(cuts))
            return list(zip(cuts, cuts[1:]))

    # A chunk may begin midway through a sequence of multiple-choice items.
    choices = list(re.finditer(r'(?m)^[ \t]*[（(](\d+)[）)]\s*\S', text))
    for i, first in enumerate(choices[:-1]):
        run = [first]
        for m in choices[i + 1:]:
            if int(m.group(1)) != int(run[-1].group(1)) + 1:
                break
            run.append(m)
        if len(run) < 2:
            continue
        end = len(text)
        next_main = next((m for m in main if m.start() > run[-1].start()), None)
        if next_main:
            end = next_main.start()
        segments = [text[m.start():(run[j + 1].start() if j + 1 < len(run) else end)] for j, m in enumerate(run)]
        if not all(re.search(r'(?i)(?:\(\s*[BCD]\s*\)|\b[B-D]\.)', s) for s in segments):
            continue
        cuts = [0] + [m.start() for m in run[1:]]
        if end < len(text):
            cuts.append(end)
        return list(zip(cuts, cuts[1:] + [len(text)]))

    # Parenthesized numbered questions: require a run starting at 1 with at
    # least 1 and 2. A section's title/preamble stays with the first question.
    marks = list(re.finditer(r'(?m)^[ \t]*[（(](\d+)[）)]\s*\S', text))
    for i, first in enumerate(marks):
        if first.group(1) != '1':
            continue
        preceding = text[:first.start()]
        parent = list(re.finditer(r'(?m)^[ \t]*\d+\.[ \t]*(?=\S)', preceding))
        section = list(re.finditer(r'(?im)^[ \t]*(?:\*\*)?(?:I|II|III|IV|V)\s*[.、 ]', preceding))
        if parent and (not section or parent[-1].start() > section[-1].start()):
            parent_line = preceding[parent[-1].start():].splitlines()[0]
            if not re.search(r'(?i)select\s+the\s+correct\s+choice|multiple.choice|选择题', parent_line):
                continue
        run = [first]
        for item in marks[i + 1:]:
            if int(item.group(1)) != len(run) + 1:
                break
            run.append(item)
        if len(run) >= 2:
            boundaries = [0] + [m.start() for m in run[1:]]
            # A following major section belongs to neither the final choice nor
            # its options, and is kept together as a separate passage.
            tail = re.search(r'(?im)^[ \t]*(?:\*\*)?(?:II|III|IV|V)\s*[.、 ]', text[run[-1].end():])
            if tail:
                boundaries.append(run[-1].end() + tail.start())
                application = re.search(r'(?im)^[ \t]*(?:\*\*)?III\s*[.、 ]', text[boundaries[-1]:])
                if application:
                    section = boundaries[-1] + application.start()
                    main = list(re.finditer(r'(?m)^[ \t]*(\d+)\.[ \t]*(?=\S)', text[section:]))
                    # Many converted documents render every list item as 1.
                    # Only split after an unambiguous consecutive 2, 3 run.
                    for j, mark in enumerate(main[:-1]):
                        if mark.group(1) == '2' and main[j + 1].group(1) == '3':
                            boundaries.extend([section + mark.start(), section + main[j + 1].start()])
                            break
            boundaries.append(len(text))
            return list(zip(boundaries, boundaries[1:]))

    # Recall sheets often list unrelated topics as blank-line-separated
    # paragraphs. Only enable this for explicitly labelled recall material and
    # known outline sections, never ordinary notes or textbooks.
    if not re.search(r'回忆版|回忆整理|考试回忆|考题回忆', text):
        return whole
    header = re.search(r'(?m)^\s*(?:代码填空|程序填空|解答题|大题|应用题)\s*[：:]\s*$', text)
    if not header:
        return whole
    blocks = list(re.finditer(r'(?m)\S[^\n]*(?:\n(?!\s*\n)[^\n]+)*', text[header.end():]))
    # A list needs several substantive topics. Section headings are kept with
    # the following topic. Application prompts and their substeps stay intact.
    starts = []
    pending = None
    for block in blocks:
        pos = header.end() + block.start()
        body = block.group().strip()
        if re.fullmatch(r'(?:代码填空|程序填空|解答题|大题|应用题)\s*[：:]', body):
            if body.startswith('应用题'):
                if starts:
                    starts.append(pos)
                break
            pending = pos
            continue
        if len(body) < 4:
            continue
        starts.append(pending if pending is not None else pos)
        pending = None
    if len(starts) < 3:
        return whole
    boundaries = [0] + starts[1:] + [len(text)]
    return list(zip(boundaries, boundaries[1:]))
