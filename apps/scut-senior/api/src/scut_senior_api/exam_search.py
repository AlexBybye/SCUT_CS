"""Request-local exam search signals. History supplies keywords, never evidence."""
import re

EXAM = re.compile(r"往年|历年|真题|原题|试卷|试题|考过|哪年考")
REFERENCE = re.compile(r"这道|这题|上题|上一题|[这该此](?:个|一)?(?:知识点|考点|定理|方法|题型)|刚才|上面|上述")
MODEL_QUERY = re.compile(r"(?:请问)?你(?:现在|当前)?(?:是|用的是|使用的是|用的|使用的)(?:什么|哪个|哪种|哪一款)(?:大语言|大)?模型(?:呢|啊|呀)?[？?。!！]*")
SEQUENCE = re.compile(r"单调(?:且|性与)?有界|单调.{0,12}(?:上界|下界|有界)")
RECURRENCE = re.compile(r"递推|递归数列|[a-z]_\{?n\s*\+\s*1", re.I)
THEOREM = re.compile(r"[\u4e00-\u9fffA-Za-z]{2,14}(?:定理|法则|算法|判别法|不等式|公式)")
PAPER = re.compile(r"(?:19|20)\d{2}.*(?:[AB]|卷|试题|考试|期末|真题)|(?:试卷|期末考试)", re.I)
ANSWER = re.compile(r"^\s*(?:[#>*]+\s*)*(?:参考答案|答案|解答|解|解析|证|solution|answer)\s*[:：]", re.I)


def contextual_exam(question, history):
    if not EXAM.search(question):
        return ""
    if SEQUENCE.search(question):
        return "数列 单调有界收敛定理 极限存在性证明"
    if not REFERENCE.search(question):
        return ""
    if re.search(r"换个问题|换个话题|另问|转到", question):
        return ""
    sequence_topic = ""
    for turn in reversed(history[-4:]):
        if not turn.share_with_planner:
            break
        text = turn.content[:1600]
        if SEQUENCE.search(text) and re.search(r"数列|极限|收敛", text):
            sequence_topic = "数列 单调有界收敛定理 极限存在性证明"
            if RECURRENCE.search(text):
                return sequence_topic + " 递推数列"
            continue
        if sequence_topic:
            if turn.role == "user" and REFERENCE.search(text):
                continue
            break
        names = THEOREM.findall(text)
        if names:
            return " ".join(dict.fromkeys(names[:2]))
        labels = re.findall(r"(?:知识点|考点|主题)[：:]\s*[*“「]*([\w -]{2,24})|\*\*([\w -]{2,20})\*\*", text)
        for pair in labels:
            label = "".join(pair)
            if not re.search(r"真题|题目|自测|自拟|答案|问题|资料|提示|解析|结论", label):
                return label
        if turn.role == "user" and not REFERENCE.search(text):
            focus = re.fullmatch(r"(?:请|能不能)?(?:讲讲|讲解|解释一下|介绍一下|什么是|如何理解)?([\w -]{2,32}?)(?:是什么|怎么用|怎么理解|的定义)?[？?。]*", text.strip())
            if focus and not EXAM.search(text):
                return focus[1]
            break
    return sequence_topic


def exam_query(question, topic, *, retry=False, answer=False):
    """Keep locators and answer restrictions, not conversational filler."""
    qualifiers = re.findall(
        r"(?:19|20)\d{2}年?|[ABab]\s*卷|卷\s*[ABab]|第\s*\d+\s*题|"
        r"只要题目|不要答案|不看答案|只给提示|提示|标准答案|官方答案|原答案|答案|解析|解答|解法|怎么做",
        question,
    )
    if retry and SEQUENCE.search(topic):
        topic = "数列 证明 极限存在 单调 有界" + (" 递推" if "递推" in topic else "")
    role = ("参考答案 解答" if answer else "期末考试 试卷") if retry else "往年真题"
    return " ".join(dict.fromkeys([role, topic, *qualifiers]))[:1200]


def viable_stem(source):
    text = source.text.strip()
    if ANSWER.match(text) or source.evidence_role in {"answer", "outline"}:
        return False
    if re.search(r"\ufffd|[\x00-\x08]|(?:\(cid:\d+\)){2}", text):
        return False
    return bool((source.evidence_role == "question" or source.question_id or PAPER.search(source.source_title))
                and re.search(r"求|证明|试证|计算|设|判断|下列|写出|说明|简述|分析|设计|给定|[？?]|_{2,}|[（(]\s*[）)]|prove|find", text, re.I))


def topic_match(topic, source):
    text = re.sub(r"\s+", "", source.text)
    if SEQUENCE.search(topic):
        return bool(SEQUENCE.search(text) or
                    (RECURRENCE.search(text) and re.search(r"极限|收敛|lim", text)
                     and re.search(r"证明|试证|存在|有界|单调", text)))
    return any(word in text for word in topic.split() if len(word) >= 2)
