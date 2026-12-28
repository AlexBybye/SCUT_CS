"""Local host configuration. Only the two named platform providers are shared."""
import base64
import ctypes
import json
import os
import re
import secrets
import sys
import threading
from pathlib import Path

FROZEN = getattr(sys, "frozen", False)
ROOT = Path(sys._MEIPASS) if FROZEN else Path(__file__).resolve().parents[2]
HOME = Path(sys.executable).parent if FROZEN else ROOT / ".local"
DATA = Path(os.environ["LOCALAPPDATA"]) / "SCUT-Senior"
ASSETS = ROOT if FROZEN else HOME
CALLBACK = "/api/v1/auth/github/callback"
FIELDS = ("GITHUB_CLIENT_ID", "GITHUB_CLIENT_SECRET", "OPENROUTER_API_KEY", "ZHIPU_API_KEY")
ALLOWED = {*FIELDS, "BYOK_MASTER_KEY", "BYOK_KEY_VERSION", "MAINTAINER_GITHUB_LOGINS",
           "MAINTAINER_GITHUB_USER_IDS", "AGENT_DECISION_MODE", "GITHUB_CALLBACK_URL", "RETRIEVAL_RANKING_STRATEGY"}


def read_config(path):
    result = {}
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        m = re.fullmatch(r"(?:export\s+)?SCUT_SENIOR_(\w+)=(.*)", line.strip())
        if m and m[1] in ALLOWED:
            value = m[2].strip()
            if len(value) >= 2 and value[0] in ("'", '"') and value[0] == value[-1]:
                value = value[1:-1]
            result[m[1]] = value
    return result


class Blob(ctypes.Structure):
    _fields_ = [("length", ctypes.c_uint32), ("data", ctypes.c_void_p)]


def protect(data, decrypt=False):
    buf = ctypes.create_string_buffer(data)
    src = Blob(len(data), ctypes.addressof(buf))
    dest = Blob()
    api = ctypes.windll.crypt32
    fn = api.CryptUnprotectData if decrypt else api.CryptProtectData
    if not fn(ctypes.byref(src), None, None, None, None, 1, ctypes.byref(dest)):
        raise ValueError("无法访问本机加密配置，请使用创建配置的 Windows 账号。")
    try:
        return ctypes.string_at(dest.data, dest.length)
    finally:
        ctypes.windll.kernel32.LocalFree(ctypes.c_void_p(dest.data))


def profile(data=DATA):
    path = data / "host.dpapi"
    return json.loads(protect(path.read_bytes(), True)) if path.exists() else {}


def save_profile(values, data=DATA):
    data.mkdir(parents=True, exist_ok=True)
    if not values.get("BYOK_MASTER_KEY"):
        if (data / "online.db").exists():
            raise ValueError("已有数据库缺少 BYOK 主密钥，请恢复原加密配置。")
        values["BYOK_MASTER_KEY"] = base64.b64encode(secrets.token_bytes(32)).decode()
    temp = data / ("host-" + secrets.token_hex(8) + ".tmp")
    temp.write_bytes(protect(json.dumps(values).encode()))
    temp.replace(data / "host.dpapi")


def check_credentials(cfg):
    if not all(cfg.get(k) for k in FIELDS[:2]):
        raise ValueError("需要 GitHub OAuth Client ID 和 Client Secret。")


def make_app(mode, store, url, cfg, data, *, evaluation=None):
    check_credentials(cfg)
    if not cfg.get("BYOK_MASTER_KEY"):
        raise ValueError("缺少 BYOK 加密主密钥，已阻止启动。")
    model = (HOME if store.resolve() == (HOME / "corpus-store").resolve() else ASSETS) / "models/bge-small-zh-v1.5"
    if not all((model / name).is_file() for name in ("model.onnx", "tokenizer.json")):
        raise ValueError("缺少 BGE 模型，无法开启向量检索。")
    active = json.loads((store / "active.json").read_text(encoding="utf-8"))
    version = active["active_corpus_version"]
    candidate = store / "candidates" / version
    courses = [name for name, on in active["course_switches"].items() if on]
    if (not courses or not all((candidate/"vectors"/(c+".db")).is_file() for c in courses)
            or json.loads((candidate/"metadata.json").read_text(encoding="utf-8")).get("embedding_model_id") != model.name):
        raise ValueError("课程库缺少匹配的 BGE 向量索引，已阻止降级。")
    data.mkdir(parents=True, exist_ok=True)
    os.environ["SCUT_SENIOR_APP_ROOT"] = str(ROOT)
    from scut_senior_api.config import Settings
    has_platform_key = any(cfg.get(key, "").strip() for key in FIELDS[2:])
    ranking = cfg.get("RETRIEVAL_RANKING_STRATEGY", "hybrid_v2")
    reranker = model.parent / "bge-reranker-base"
    if ranking == "hybrid_v3" and not all((reranker / name).is_file() for name in ("model.onnx", "tokenizer.json")):
        raise ValueError("Hybrid V3 缺少本地重排模型。请使用包含重排模型的完整桌面包或补齐项目模型目录。")
    settings = Settings(
        identity_mode="github_oauth", storage_mode="sqlite",
        model_mode="openrouter_platform" if has_platform_key else "byok_only",
        database_path=data / "online.db", retrieval_mode="local_corpus", corpus_store_path=store,
        dense_retrieval_enabled=True, onnx_embedding_model_path=model,
        retrieval_ranking_strategy=ranking, onnx_reranker_path=reranker,
        agent_decision_mode=mode, github_client_id=cfg[FIELDS[0]], github_client_secret=cfg[FIELDS[1]],
        github_callback_url=url + CALLBACK, post_login_redirect_url=url + "/",
        openrouter_api_key=cfg.get(FIELDS[2]) or None, zhipu_api_key=cfg.get(FIELDS[3]) or None,
        byok_master_key=cfg["BYOK_MASTER_KEY"], byok_key_version=int(cfg.get("BYOK_KEY_VERSION", 1)),
        maintainer_github_logins=tuple(x.strip() for x in cfg.get("MAINTAINER_GITHUB_LOGINS","").split(",") if x.strip()),
        maintainer_github_user_ids=tuple(int(x) for x in cfg.get("MAINTAINER_GITHUB_USER_IDS","").split(",") if x.strip().isdigit()))
    settings.assert_safe()
    # Only the explicit desktop configuration supplies credentials.
    for key in list(os.environ):
        if key.startswith("SCUT_SENIOR_") and key != "SCUT_SENIOR_APP_ROOT":
            del os.environ[key]
    from scut_senior_api.main import create_app
    app = create_app(settings, desktop_evaluation=evaluation)
    gateway = app.state.retrieval
    if gateway.embedding is None:
        raise ValueError("ONNX 向量检索初始化失败。")
    gateway.search([courses[0]], "算法时间复杂度")
    return app


def start_api(sock, mode, store, url, cfg, data, *, evaluation=None):
    import uvicorn
    app = make_app(mode, store, url, cfg, data, evaluation=evaluation)
    @app.middleware("http")
    async def instance_header(request, call_next):
        response = await call_next(request)
        if request.url.path == "/" and hasattr(app.state, "desktop_nonce"):
            response.headers["X-SCUT-Instance"] = app.state.desktop_nonce
        return response

    server = uvicorn.Server(uvicorn.Config(app, log_config=None, access_log=False, ws="none",
        loop="asyncio", http="h11", timeout_graceful_shutdown=5))
    thread = threading.Thread(target=server.run, kwargs={"sockets": [sock]}, daemon=True)
    thread.start()
    return server, thread
