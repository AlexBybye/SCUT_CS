"""Production Bilibili intent contract; all provider/OAuth/search inputs synthetic."""
import json
import unicodedata
from datetime import UTC, datetime
from urllib.parse import parse_qs, urlsplit

import pytest
from fastapi.testclient import TestClient
from scut_senior_api.adapters.answer_parsing import parse_answer_content
from scut_senior_api.adapters.bilibili import BilibiliLinkDiscoveryAdapter, compact_user_topic
from scut_senior_api.adapters.openrouter import HttpResponse, _build_structured_request
from scut_senior_api.adapters.byok import _build_byok_request
from scut_senior_api.config import Settings
from scut_senior_api.contracts import WorkflowRunRequest
from scut_senior_api.main import create_app
from scut_senior_api.model_catalog import ModelHealthResult
from scut_senior_api.ports import ConversationTurn, GeneratedAnswer, RetrievedSource, RetrievalBatch
from scut_senior_api.service import _select_bilibili_keywords
from test_auth_integration import FakeGitHubOAuthAdapter, start_and_finish_login


def select(answer, question, *, outer=None, course="计算机网络"):
    return _select_bilibili_keywords(
        generated=answer, related_topics=answer.related_topics,
        authoritative_query=question, request_input=outer or question,
        course_title=course, course_id="computer_networks",
    )


@pytest.mark.parametrize("question,intent", [
    ("为什么TCP在拥塞时要调小窗口？能讲得通俗一点吗？", "TCP 拥塞窗口调整原理"),
    ("它和流量控制有什么区别？", "TCP 拥塞控制与流量控制区别"),
    ("这个为什么能正常工作？", "C++ 模板实例化原理"),
    ("0-1 背包", "0-1 背包动态规划"),
    ("矩阵秩和线性相关究竟有什么联系？", "矩阵秩与线性相关性的关系"),
])
def test_explicit_semantic_intent_takes_precedence(question, intent):
    answer = GeneratedAnswer("## 无关历史主题\n回答内容", related_topics=("旧知识点",),
                             bilibili_search_keywords=("旧关键词",), bilibili_search_intent=intent)
    assert select(answer, question) == ((intent,), "model_bilibili_search_intent", 1)


@pytest.mark.parametrize("raw", [
    "为什么TCP在拥塞时要调小窗口？", "我想知道这个为什么能工作", "能不能讲得通俗一点",
    "https://example.test/private", "请搜索我昨天的事情", "我的邮箱是a@example.test",
])
def test_raw_or_malformed_model_intent_rejected(raw):
    result=select(GeneratedAnswer("## 结论\n解释内容", bilibili_search_intent=raw,
                                  bilibili_search_keywords=(raw,)), raw)
    assert result==(("计算机网络",), "course_topic_fallback", 1)


def test_model_missing_metadata_fallback_and_standalone_terms():
    assert select(GeneratedAnswer("## TCP 拥塞窗口调整\n解释", related_topics=()),
                  "这个是为什么？")[0]==("TCP 拥塞窗口调整",)
    assert select(GeneratedAnswer("回答", related_topics=("TCP 流量控制","旧主题")),
                  "什么是这个？")[0]==("TCP 流量控制",)
    assert select(GeneratedAnswer("回答"), "C++",outer="另一段原话")[:2]==(("C++",),"standalone_technical_topic")
    assert select(GeneratedAnswer("回答"), "0-1 背包")[:2]==(("0-1 背包",),"standalone_technical_topic")
    assert compact_user_topic("请给我讲一下 C++ 模板")==""
    assert select(GeneratedAnswer("回答"), "它是怎样运作的？")[:2]==(("计算机网络",),"course_topic_fallback")
    assert select(GeneratedAnswer("回答",bilibili_search_keywords=("TCP 拥塞控制","流量控制")), "为什么这个？")[0]==("TCP 拥塞控制",)


def test_sidecar_and_legacy_json_metadata_are_not_visible():
    expected="TCP 拥塞控制与流量控制区别"
    ans=parse_answer_content('正文 <!-- scut-meta: {"related_topics":["TCP"],"bilibili_search_intent":"'+expected+'"} -->')
    assert ans.repository_answer=="正文" and ans.bilibili_search_intent==expected
    ans=parse_answer_content(json.dumps({"repository_answer":"正文","bilibili_search_intent":expected}))
    assert ans.repository_answer=="正文" and ans.bilibili_search_intent==expected


class ModelTransport:
    def __init__(self, answers):
        self.answers=list(answers)
        self.calls=[]
    def post_json(self, url, *, headers, payload, timeout_seconds):
        self.calls.append(payload)
        assert self.answers, "unexpected additional model call"
        return HttpResponse(status_code=200,body=json.dumps({
            "choices":[{"message":{"content":self.answers.pop(0)}}]
        },ensure_ascii=False).encode())


class HealthChecker:
    def check(self, ids):
        return {i:ModelHealthResult("available",datetime.now(UTC)) for i in ids}


class SyntheticRetrieval:
    def __init__(self):
        self.calls=[]
    def is_course_available(self,course_id):
        return course_id=="computer_networks"
    def search(self,course_ids,query,**kwargs):
        self.calls.append((tuple(course_ids),query))
        return RetrievalBatch((RetrievedSource(
            chunk_id="synthetic:tcp:1", course_id="computer_networks", source_id="synthetic-tcp",
            source_title="合成网络学习材料", text="TCP拥塞控制根据网络拥塞调整窗口，流量控制根据接收窗口调节发送。",
            locator_type="page",locator_start=1,locator_end=1,question_id=None,
            heading_path=("TCP 拥塞控制",),
        ),),"synthetic-version","synthetic-pack")


class RecordingDiscovery:
    def __init__(self):
        self.calls=[]
    def discover(self,**kwargs):
        self.calls.append(kwargs)
        return BilibiliLinkDiscoveryAdapter().discover(**kwargs)


def request(conversation_id, text, *, enabled=True, scope="course_first"):
    return {
        "workflow_type":"knowledge_qa","course_scope":"single","course_id":"computer_networks",
        "allowed_course_ids":[],"conversation_id":conversation_id,"model_source":"platform_default",
        "provider_id":"openrouter","model_id":"google/gemma-4-26b-a4b-it:free",
        "user_input":text,"answer_mode":"concise","tone":"teaching_assistant","knowledge_scope":scope,
        "include_bilibili_resources":enabled,"context_refs":[],"attachments":[],
        "workflow_payload":{"question":text},
    }


def app_client(tmp_path, answers):
    transport=ModelTransport(answers)
    auth=FakeGitHubOAuthAdapter()
    settings=Settings(app_env="test",database_path=tmp_path/"intent.db",
        openrouter_api_key="synthetic-no-network",github_client_id="test-id",github_client_secret="test-secret",
        github_callback_url="https://testserver/api/v1/auth/github/callback",post_login_redirect_url="https://frontend.test/",
        agent_decision_mode="rule",dense_retrieval_enabled=False,maintenance_scheduler_enabled=False)
    app=create_app(settings,model_http_client=transport,model_health_checker=HealthChecker(),github_oauth_adapter=auth)
    retrieval=SyntheticRetrieval(); discovery=RecordingDiscovery()
    app.state.service.retrieval=retrieval
    app.state.service.resources=discovery
    client=TestClient(app,base_url="https://testserver")
    start_and_finish_login(client,auth)
    r=client.post("/api/v1/conversations",json={"course_id":"computer_networks"})
    assert r.status_code==201,r.text
    return client,r.json()["conversation_id"],transport,retrieval,discovery


def answer(intent):
    return '拥塞控制根据网络拥塞调整窗口。[S1]\n<!-- scut-meta: '+json.dumps({
        "related_topics":["TCP 拥塞控制"],"bilibili_search_intent":intent
    },ensure_ascii=False)+' -->'


def test_real_workflow_entry_single_and_followup_intent(tmp_path):
    first="为什么TCP在拥塞时要缩小窗口？请通俗讲解。"
    followup="它和流量控制有什么区别？"
    intent1="TCP 拥塞窗口调整原理"; intent2="TCP 拥塞控制与流量控制区别"
    client,cid,transport,retrieval,discovery=app_client(tmp_path,[answer(intent1),answer(intent2)])
    for raw,intent in ((first,intent1),(followup,intent2)):
        r=client.post("/api/v1/workflow-runs",json=request(cid,raw))
        assert r.status_code==201,r.text
        result=r.json()
        assert result["run_status"]=="completed",result
        assert result["external_resources"][0]["query_keywords"]==[intent]
        assert parse_qs(urlsplit(result["external_resources"][0]["url"]).query)=={"keyword":[intent]}
        assert raw not in str(discovery.calls[-1]["keywords"])
        assert "scut-meta" not in str(result["answer_blocks"])
        event=next(x for x in result["trace"] if x["node"]=="bilibili_link_discovery")
        assert event["result"]["reason_code"]=="model_bilibili_search_intent"
    assert len(transport.calls)==2 and len(discovery.calls)==2
    assert retrieval.calls[0][1]==unicodedata.normalize("NFKC",first)  # Bilibili projection must not change course RAG
    second_messages=transport.calls[1]["messages"]
    assert any(unicodedata.normalize("NFKC",first) in unicodedata.normalize("NFKC",m["content"]) for m in second_messages)
    assert any(unicodedata.normalize("NFKC",followup) in unicodedata.normalize("NFKC",m["content"]) for m in second_messages)


def test_real_entry_disabled_and_course_only_unchanged(tmp_path):
    client,cid,transport,retrieval,discovery=app_client(tmp_path,[answer("TCP 拥塞控制原理"),answer("TCP 流量控制")])
    for enabled,scope in ((False,"course_first"),(True,"course_only")):
        r=client.post("/api/v1/workflow-runs",json=request(cid,"TCP 拥塞控制原理",enabled=enabled,scope=scope))
        assert r.status_code==201,r.text
        assert r.json()["external_resources"]==[]
    assert len(transport.calls)==2
    assert discovery.calls==[]


def test_shared_provider_prompts_use_current_turn_and_history():
    req=WorkflowRunRequest.model_validate(request("00000000-0000-0000-0000-000000000001","它和流量控制有什么区别？"))
    history=(ConversationTurn("user","TCP拥塞控制是什么？"),ConversationTurn("assistant","TCP调整拥塞窗口。"))
    for payload in (_build_structured_request(req,[],history),
                    _build_byok_request(req,[],history,max_tokens=1024,temperature=0.2)):
        assert "bilibili_search_intent" in payload["messages"][0]["content"]
        assert "TCP拥塞控制是什么？" in str(payload["messages"])


def test_nearly_verbatim_sentence_is_not_a_topic():
    assert select(GeneratedAnswer("正文",bilibili_search_intent="TCP在网络拥塞时要缩小发送窗口"),
                  "为什么TCP在网络拥塞时要缩小发送窗口？")[0]==("计算机网络",)


def test_real_stream_entry_with_missing_meta_and_answer_heading(tmp_path):
    client,cid,transport,retrieval,discovery=app_client(tmp_path,[
        "## TCP 拥塞窗口调整原理\n拥塞控制根据网络拥塞调整窗口。[S1]"
    ])
    raw="为什么它要在这个阶段把窗口调小？"
    r=client.post("/api/v1/workflow-runs/stream",json=request(cid,raw))
    assert r.status_code==200,r.text
    events=[json.loads(line) for line in r.text.splitlines() if line.strip()]
    result=events[-1]["result"]
    assert events[-1]["kind"]=="result" and result["run_status"]=="completed"
    assert result["external_resources"][0]["query_keywords"]==["TCP 拥塞窗口调整原理"]
    assert len(transport.calls)==1 and len(discovery.calls)==1
    assert raw not in str(discovery.calls)


def test_real_entry_model_failure_never_exports_raw_question(tmp_path):
    client,cid,transport,retrieval,discovery=app_client(tmp_path,["",""])
    raw="这样为什么行？"
    r=client.post("/api/v1/workflow-runs",json=request(cid,raw))
    assert r.status_code!=201 or not r.json()["external_resources"]
    assert discovery.calls==[]
