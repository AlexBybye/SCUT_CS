from pathlib import Path
from types import SimpleNamespace
import json

from scut_senior_api.study_passages import passage_ranges
from scut_senior_api.evidence_windows import context_for_answer

ROOT = Path(__file__).resolve().parents[2]


def sample(number):
    return (ROOT / 'knowledge' / 'data_structure' / f'data-structure-{number}.md').read_text(encoding='utf-8')


def test_real_exam_and_recall_keep_offsets_and_topics():
    for number in ('016', '018', '019'):
        text = sample(number)
        ranges = passage_ranges(text)
        assert ranges[0][0] == 0 and ranges[-1][1] == len(text)
        assert all(a < b and (i == 0 or ranges[i-1][1] == a) for i, (a, b) in enumerate(ranges))
        assert ''.join(text[a:b] for a, b in ranges) == text
    text = sample('018')
    first = text[slice(*passage_ranges(text)[0])]
    assert '(1)' in first and '(A)' in first and '(D)' in first
    assert '(2)' not in first
    text = sample('019')
    passages = [text[a:b] for a, b in passage_ranges(text)]
    assert any('AVL 右旋' in p and '哈希' not in p for p in passages)
    assert any('哈希线性' in p and '拓扑排序' not in p for p in passages)
    assert any('拓扑排序' in p and '哈希线性' not in p for p in passages)


def test_conservative_fallbacks():
    for text in ('ordinary short text', '一、课本\n\n1. 例子\n\n2. 分析',
                 '```\n(1) first\n(2) second\n```', '$$\n(1) x\n(2) y\n$$'):
        assert passage_ranges(text) == [(0, len(text))]
    subordinate = '2.Given characters and frequencies a:10, b:20\n\n(1) Build the tree.\n\n(2) Give codes.'
    assert passage_ranges(subordinate) == [(0, len(subordinate))]
    exam = sample('020')
    parts = [exam[a:b] for a, b in passage_ranges(exam)]
    huffman = next(p for p in parts if 'Given the characters and their frequencies' in p)
    assert 'Construct the Huffman tree' in huffman and 'Derive the Huffman codes' in huffman
    assert "'a' (10)" in huffman


def test_actual_runtime_chunks():
    import pytest
    from scut_senior_api.study_retrieval import best_passage
    paths = list((ROOT / '.local/corpus-store/candidates').glob('*/courses/data_structure.json'))
    if not paths:
        pytest.skip('local corpus unavailable')
    chunks = json.loads(paths[0].read_text(encoding='utf-8'))['chunks']
    cases = [
        ('015', 'c05', 'DFS 深度优先', ['Depth-first traversal', 'image-006', 'A. acbdieghf'], ['collision refers']),
        ('020', 'c04', '哈夫曼 Huffman', ["'a' (10)", 'Construct the Huffman', 'Derive the Huffman', '(3)'], ['Consider a hash table', 'int sum']),
        ('021', 'c04', 'linked list reverse first m', ['reverse the order of the first m nodes'], ['post-order traversal', 'int sum']),
    ]
    for number, suffix, query, required, excluded in cases:
        text = next(c['text'] for c in chunks if c['source_id'] == 'data-structure-' + number and c['chunk_id'].endswith(suffix))
        start, end = best_passage(query, text, 'data_structure')
        fragment = text[start:end]
        assert all(s in fragment for s in required)
        assert all(s not in fragment for s in excluded)


def test_context_selects_recall_topic_and_keeps_source_id():
    text = sample('019')
    source = SimpleNamespace(text=text, source_title='回忆版', course_id='data_structure',
                             chunk_id='course:1', heading_path=[], locator_type='page',
                             locator_start=1, locator_end=1)
    output = context_for_answer([source], 'AVL 右旋操作', [])
    assert output.startswith('[S1] ')
    data = json.loads(output[5:])
    assert any('代码填空' in part['内容'] for part in data['原文'])
    fragment = data['原文'][-1]
    assert 'AVL 右旋' in fragment['内容']
    assert '哈希线性' not in fragment['内容']
    assert text[fragment['起点']:fragment['起点'] + len(fragment['内容'])] == fragment['内容']
