"""SCUT Senior desktop host. No shell scripts or inherited server secrets."""
import json
import os
import queue
import re
import socket
import subprocess
import sys
import tempfile
import threading
import traceback
import tkinter as tk
import webbrowser
from pathlib import Path
from tkinter import ttk, messagebox
from urllib.request import build_opener, ProxyHandler
from collections import deque

import desktop_style as theme
from splash_runtime import StartupSplash
from full_host import (ASSETS, HOME, DATA, ROOT, FROZEN, CALLBACK, FIELDS, check_credentials, profile,
                       read_config, save_profile, start_api)
import ctypes
import secrets
import winreg
from urllib.error import HTTPError
from urllib.parse import urlsplit, parse_qs

INSTALL = "https://tailscale.com/download/windows"
REGISTER = "https://login.tailscale.com/start"
PRODUCT = "SCUT SENIOR HARNESS"


def find_cli():
    paths = [Path(os.environ["ProgramFiles"]) / "Tailscale/tailscale.exe"]
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,
                            r"SYSTEM\CurrentControlSet\Services\Tailscale") as key:
            image = os.path.expandvars(winreg.QueryValueEx(key, "ImagePath")[0])
            paths.append(Path(image.split('"')[1] if image.startswith('"') else image.split()[0])
                         .with_name("tailscale.exe"))
    except OSError:
        pass
    return next((p for p in paths if p.is_file()), paths[0])


CLI = find_cli()
MODES = {
    "规则基线  ·  Rule": ("rule", "按现有规则决定检索与回答步骤。"),
    "确定性策略  ·  Deterministic": ("deterministic", "根据检索结果判断是否改写查询并再次检索。"),
    "模型决策  ·  Model": ("model", "单课复习由模型选择资料、补查、调阅统计或澄清。可能多用一次模型调用。"),
    "影子对照  ·  Shadow": ("shadow", "保留规则路径。当前在线版本跳过额外的影子模型调用。"),
}
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def status(*args):
    if not CLI.is_file():
        raise ValueError("请先安装并打开 Tailscale。")
    result = subprocess.run([CLI, *args, "--json"], capture_output=True,
                            timeout=8, creationflags=NO_WINDOW)
    if result.returncode:
        raise ValueError("请检查 Tailscale 是否已启动、已登录且有配置权限。")
    return json.loads(result.stdout)


def domain():
    state = status("status")
    host = (state.get("Self") or {}).get("DNSName", "").rstrip(".").lower()
    if state.get("BackendState") != "Running" or not re.fullmatch(
            r"[a-z0-9-]+(?:[.][a-z0-9-]+)+[.]ts[.]net", host):
        raise ValueError("请点击「重新连接」并确保已启用 MagicDNS。")
    return "https://" + host


def command(stop, *args):
    if not CLI.is_file():
        raise ValueError("请先安装并打开 Tailscale。")
    proc = subprocess.Popen([CLI, *args], creationflags=NO_WINDOW, stdin=subprocess.DEVNULL,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)

    proc.messages = deque(maxlen=12)

    def watch():
        with proc.stdout:
            for line in proc.stdout:
                proc.messages.append(line.decode("utf-8", errors="replace").lower())
                match = re.search(rb"https://login[.]tailscale[.]com/[a-zA-Z0-9_/?=&.-]+", line)
                if match and not stop.is_set():
                    webbrowser.open(match[0].decode())

    threading.Thread(target=watch, daemon=True).start()
    return proc


def start_tray(system):
    tray = CLI.with_name("tailscale-ipn.exe")
    if not tray.is_file():
        return
    session = ctypes.c_uint32()
    if not ctypes.windll.kernel32.ProcessIdToSessionId(os.getpid(), ctypes.byref(session)):
        raise ValueError("无法获取 Windows 登录会话。")
    active = subprocess.run([system/"tasklist.exe", "/FI", "IMAGENAME eq tailscale-ipn.exe",
                             "/FI", f"SESSION eq {session.value}", "/FO", "CSV", "/NH"],
                            capture_output=True, timeout=8, creationflags=NO_WINDOW)
    if b'"tailscale-ipn.exe"' not in active.stdout.lower():
        subprocess.Popen([tray], creationflags=NO_WINDOW)


def connect(stop):
    global CLI
    CLI = find_cli()
    if not CLI.is_file():
        raise ValueError("未安装 Tailscale。完成安装和注册后，点击「重新连接」。")
    system = Path(os.environ["SystemRoot"]) / "System32"
    try:
        state = status("status")
    except (ValueError, subprocess.TimeoutExpired):
        query = subprocess.run([system/"sc.exe", "query", "Tailscale"],
                               capture_output=True, creationflags=NO_WINDOW, timeout=8)
        if query.returncode == 0 and re.search(rb":\s*1\s+STOPPED", query.stdout):
            result = ctypes.windll.shell32.ShellExecuteW(
                None, "runas", str(system/"sc.exe"), "start Tailscale", None, 0)
            if result <= 32:
                raise ValueError("请批准启动 Tailscale Windows 服务。")
        for _ in range(20):
            if stop.wait(.5):
                return ""
            try:
                state = status("status")
                break
            except (ValueError, subprocess.TimeoutExpired):
                continue
        else:
            raise ValueError("Tailscale Windows 服务无法连接，请检查服务状态或当前账号的访问权限。")
    start_tray(system)
    if state.get("BackendState") == "Running":
        return domain()
    proc = command(stop, "up")
    try:
        for _ in range(120):
            if stop.wait(1):
                return ""
            if proc.poll() is not None:
                if proc.returncode:
                    raise ValueError("Tailscale 连接失败。请完成托盘客户端中的账号登录或设备批准。")
                return domain()
        raise ValueError("Tailscale 登录等待超时。在浏览器完成授权后可重新连接。")
    finally:
        if proc.poll() is None:
            proc.terminate()
            proc.wait(timeout=5)


def public_target(config, url):
    key = url[8:] + ":443"
    web = (config.get("Web") or {}).get(key, {})
    if not (config.get("AllowFunnel") or {}).get(key):
        return None
    return web.get("Handlers", {}).get("/", {}).get("Proxy", "").rstrip("/")


def has_route(config, url, local):
    scopes = [config, *(config.get("Foreground") or {}).values()]
    return any(public_target(scope, url) == local for scope in scopes)


def legacy_port(config, url):
    """Return the port of the existing background Funnel used by the old CMD scripts."""
    key = url[8:] + ":443"
    scopes = [config, *(config.get("Foreground") or {}).values()]
    for scope in scopes:
        if scope is config and public_target(scope, url) == "http://127.0.0.1:5173":
            continue
        has_443 = ("443" in (scope.get("TCP") or {}) or
                   key in (scope.get("Web") or {}) or key in (scope.get("AllowFunnel") or {}))
        if has_443:
            raise ValueError("HTTPS 443 已分配给其他 Serve / Funnel 路由。请核对 Tailscale 中占用 443 的服务。")
    if public_target(config, url) == "http://127.0.0.1:5173":
        return 5173
    return 0


def funnel_error(proc):
    details = " ".join(proc.messages)
    if any(word in details for word in ("permission denied", "access is denied", "access denied", "administrator")):
        return "Tailscale 拒绝配置 Funnel。请检查当前 Windows 账号对 Tailscale 的配置权限。"
    if any(word in details for word in ("not enabled", "not allowed", "not permitted", "enable funnel", "https certificates")):
        return "当前设备尚未获准启用 Funnel 或 HTTPS。请在浏览器或 Tailscale 管理后台完成授权。"
    return f"Funnel 命令退出（返回码 {proc.returncode}）。Tailscale 连接与公网访问是两个独立步骤。"


def ready(server, thread, local, stop):
    for _ in range(200):
        if server.started:
            break
        if not thread.is_alive() or stop.wait(.1):
            raise ValueError("服务未能启动，请检查数据库和目录权限。")
    else:
        raise ValueError("服务启动超时。")
    http = build_opener(ProxyHandler({}))
    with http.open(local + "/api/v1/health", timeout=60) as response:
        info = json.load(response)
    with http.open(local + "/", timeout=5) as response:
        if info.get("status") != "ok" or b"<html" not in response.read(1024):
            raise ValueError("本地页面检查失败。")
    caps = info["capabilities"]
    if not all(caps.get(k) for k in ("github_oauth", "byok", "local_corpus_retrieval", "workflow_runtime")):
        raise ValueError("完整功能检查失败，未开放公网。")
    return info


def oauth_probe(local, url):
    from scut_senior_api.adapters.http_security import build_direct_no_redirect_opener
    try:
        with build_direct_no_redirect_opener().open(local + "/api/v1/auth/github/start", timeout=5):
            pass
    except HTTPError as e:
        dest = urlsplit(e.headers.get("Location", ""))
        if (e.code == 302 and dest.scheme == "https" and dest.hostname == "github.com"
                and parse_qs(dest.query).get("redirect_uri") == [url + CALLBACK]):
            return
    raise ValueError("GitHub OAuth 回调检查未通过。")


def public_probe(url, nonce, stop, tunnel):
    from scut_senior_api.adapters.http_security import build_direct_no_redirect_opener
    for _ in range(18):
        if stop.is_set():
            return
        if tunnel and tunnel.poll() is not None:
            raise ValueError(funnel_error(tunnel))
        try:
            with build_direct_no_redirect_opener().open(url + "/?check=" + nonce, timeout=4) as r:
                if r.headers.get("X-SCUT-Instance") == nonce and b"<html" in r.read(1024):
                    return
        except OSError:
            pass
        stop.wait(2)
    raise ValueError("公网 HTTPS 尚未连通，请检查 Funnel 授权和 DNS 后重试。")


def run(mode, store, url, credentials, data, stop, send, *, evaluation=None):
    tunnel = thread = None
    sock = socket.socket()
    try:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        actual = connect(stop)
        if stop.is_set():
            return
        if actual != url:
            send("domain", actual)
            raise ValueError("Tailscale 域名已变更。请核对新 OAuth 回调并重新启动。")
        port = legacy_port(status("serve", "status") or {}, url)
        if evaluation is not None and (not port or credentials.get("GITHUB_CALLBACK_URL") != url + CALLBACK):
            raise ValueError("P23 仅复用原有 HTTPS 路由和回调配置。")
        try:
            sock.bind(("127.0.0.1", port))
        except OSError:
            if port:
                raise ValueError("旧版 Funnel 指向的 5173 端口仍有程序运行。请先关闭旧版 SCUT 老学长服务。") from None
            raise
        local = "http://127.0.0.1:" + str(sock.getsockname()[1])
        server, thread = start_api(sock, mode, store, url, credentials, data, evaluation=evaluation)
        nonce = secrets.token_hex(16)
        server.config.app.state.desktop_nonce = nonce
        send("note", "正在核对 GitHub 回调、课程库和平台模型…")
        info = ready(server, thread, local, stop)
        oauth_probe(local, url)
        models = server.config.app.state.model_catalog.entries
        providers = [sum(e.user_selectable and e.provider_id == name for e in models)
                     for name in ("openrouter", "zhipu")]
        count = info["retrieval_available_course_count"]
        if store and not info["local_corpus_available"]:
            raise ValueError("没有可用课程，请检查 corpus-store 的激活版本。")
        if stop.is_set():
            return
        current = legacy_port(status("serve", "status") or {}, url)
        if current != port:
            raise ValueError("启动期间 Tailscale 路由发生变化，请重试。")
        if port:
            send("note", "已接上旧版 Funnel 的 5173 入口，正在验证公网 HTTPS…")
        else:
            send("note", "正在启用 Funnel，首次使用时浏览器可能请求授权…")
            tunnel = command(stop, "funnel", local)
            for _ in range(90):
                if stop.wait(1):
                    return
                if tunnel.poll() is not None:
                    raise ValueError(funnel_error(tunnel))
                if has_route(status("serve", "status") or {}, url, local):
                    break
            else:
                raise ValueError("Tailscale 已连接。等待 Funnel 授权超时，请检查浏览器和管理后台。")
            send("note", "正在验证公网 HTTPS…")
        public_probe(url, nonce, stop, tunnel)
        if not stop.is_set():
            send("ready", (url, count, providers))
        while not stop.wait(.4):
            if not thread.is_alive():
                raise ValueError("SCUT 老学长服务意外退出。")
            if tunnel and tunnel.poll() is not None:
                raise ValueError(funnel_error(tunnel))
    finally:
        if thread:
            server.should_exit = True
        if tunnel and tunnel.poll() is None:
            tunnel.terminate()
            tunnel.wait(timeout=5)
        if thread:
            thread.join(9)
        sock.close()


def worker(events, action, *args, evaluation=None):
    try:
        if action == "connect":
            events.put(("domain", connect(*args)))
        else:
            run(*args, lambda *event: events.put(event), evaluation=evaluation)
    except Exception as exc:
        events.put(("error", str(exc) if type(exc) is ValueError and not str(exc).isascii() else
                    "启动失败，请检查网络、语料和目录权限（" + type(exc).__name__ + "）。"))
    finally:
        events.put(("done", None))


class Window:
    def __init__(self, root, testing=False, independent=False, evaluation=None, startup=None):
        self.evaluation = evaluation
        self.resume_p23 = evaluation is not None
        self.root = root
        root.title(PRODUCT)
        root.resizable(False, False)
        theme.configure(root)
        self.events = queue.Queue()
        self.stop = threading.Event()
        self.busy = self.closing = False
        self.url = ""
        self.config_file = HOME / "env.online"
        self.host = self.config_file.is_file() and HOME.name == ".local" and not independent
        self.data = HOME if self.host else DATA
        self.config_error = False
        try:
            self.cfg = {} if testing else (read_config(self.config_file) if self.host else profile())
        except Exception:
            self.cfg = {}
            self.config_error = True
        if startup is not None:
            startup.stage(2)
        initial = "model" if "--study" in sys.argv else self.cfg.get("AGENT_DECISION_MODE", "model")
        self.mode = tk.StringVar(value=next((k for k,v in MODES.items() if v[0]==initial), next(iter(MODES))))
        self.hybrid_v3 = tk.BooleanVar(value=self.cfg.get("RETRIEVAL_RANKING_STRATEGY") == "hybrid_v3")
        self.note = tk.StringVar(value="正在检查 Tailscale…")
        self.link = tk.StringVar()
        self.callback = tk.StringVar()
        self.store = HOME / "corpus-store" if self.host else ASSETS / "corpus-store"
        self.more = tk.BooleanVar(value=not self.host and not self.cfg)
        self.fields = []
        header = tk.Frame(root, bg=theme.PANEL, padx=24, pady=13)
        header.pack(fill="x")
        icon_file = (ROOT / "desktop" if FROZEN else Path(__file__).parent) / "brand.png"
        self.brand = tk.PhotoImage(file=icon_file)
        root.iconphoto(True, self.brand)
        # Windows can select the correct small/large frame from the same ICO
        # used by the browser and EXE resource; brand.png is the matching 44px header.
        if sys.platform == "win32":
            app_icon = (ROOT / "web" / ("dist" if FROZEN else "public")) / "app-icon.ico"
            root.iconbitmap(default=str(app_icon))
        tk.Label(header, image=self.brand, bg=theme.PANEL).pack(side="left", padx=(0,12))
        title = tk.Frame(header, bg=theme.PANEL)
        title.pack(side="left")
        theme.label(title, PRODUCT, size=16, bold=True).pack(anchor="w")
        theme.label(title, "服务启动器", size=9, color=theme.MUTED).pack(anchor="w")
        socials = tk.Frame(header, bg=theme.PANEL)
        socials.pack(side="right", padx=(12, 0))
        self.social_icons = []
        web_assets = ROOT / "web" / ("dist" if FROZEN else "public")
        for filename, label, destination in (
            ("social-github.png", "GitHub 主页", "https://github.com/AlexBybye"),
            ("social-bilibili.png", "哔哩哔哩主页", "https://space.bilibili.com/426312700"),
        ):
            # Both desktop builds carry the exact same assets as the web header.
            icon = tk.PhotoImage(file=web_assets / filename)
            icon = icon.subsample(max(1, (icon.height() + 19) // 20))
            self.social_icons.append(icon)
            link_button = ttk.Button(socials, style="Social.Link.TButton", text=label,
                                     image=icon, compound="none", takefocus=True,
                                     cursor="hand2", command=lambda url=destination: webbrowser.open(url))
            link_button.pack(side="left", padx=(2, 0))
            theme.add_tooltip(link_button, label)
        theme.label(header, "项目主机" if self.host else "独立部署",
                    color=theme.ACCENT, bold=True).pack(side="right")
        tk.Frame(root, bg=theme.LINE, height=1).pack(fill="x")

        body = tk.Frame(root, bg=theme.PAGE)
        body.pack(fill="x", padx=24, pady=(18, 12))
        body.columnconfigure(0, weight=1, minsize=420)
        body.columnconfigure(1, minsize=232)
        choices = theme.section(body)
        choices.grid(row=0, column=0, sticky="nsew", padx=(0,12))
        theme.label(choices, "复习模式", size=13, bold=True).pack(anchor="w", pady=(0,9))
        modes = tk.Frame(choices, bg=theme.PANEL)
        modes.pack(fill="x")
        self.inputs = []
        for index, (key, (code, _)) in enumerate(MODES.items()):
            modes.columnconfigure(index % 2, weight=1, uniform="modes")
            button = ttk.Radiobutton(modes, style="Mode.TRadiobutton", value=key,
                                     variable=self.mode, text=key.split("  ·")[0] + "  " + code.title())
            button.grid(row=index//2, column=index%2, padx=3, pady=3, sticky="ew")
            self.inputs.append(button)
        self.description = tk.StringVar(value=MODES[self.mode.get()][1])
        self.mode.trace_add("write", lambda *_: self.description.set(MODES[self.mode.get()][1]))
        theme.label(choices, textvariable=self.description, wraplength=380, color=theme.MUTED,
                    size=9).pack(fill="x", pady=(8, 0))

        ranking_toggle = ttk.Checkbutton(choices, text="启用 Hybrid V3（本地重排，需 Model 模式）",
                                         variable=self.hybrid_v3)
        ranking_toggle.pack(anchor="w", pady=(6, 0))
        self.inputs.append(ranking_toggle)

        connections = theme.section(body)
        connections.grid(row=0, column=1, sticky="nsew")
        theme.label(connections, "连接状态", size=13, bold=True).pack(anchor="w", pady=(0,8))
        self.connection = self.status_row(connections, "Tailscale", "检测中")
        self.funnel = self.status_row(connections, "公网 Funnel", "待启动")
        self.detect = ttk.Button(connections, text="重新连接", style="Quiet.TButton",
                                 command=lambda: self.begin("connect", self.stop))
        self.detect.pack(fill="x", pady=(7, 0))

        settings = theme.section(body)
        settings.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(12,0))
        settings.columnconfigure(1, weight=1)
        links = tk.Frame(settings, bg=theme.PANEL)
        links.grid(row=0, column=0, columnspan=3, sticky="ew", pady=(0,6))
        theme.label(links, "服务配置", size=13, bold=True).pack(side="left")
        commands = tk.Frame(links, bg=theme.PANEL)
        commands.pack(side="right")
        for title, target in (("安装 Tailscale", INSTALL), ("注册", REGISTER),
                              ("GitHub OAuth", "https://github.com/settings/developers")):
            ttk.Button(commands, text=title, style="Link.TButton",
                       command=lambda a=target: webbrowser.open(a)).pack(side="left", padx=(10,0))
        theme.label(settings,"OAuth 回调").grid(row=1,column=0, sticky="w", padx=(0,12))
        ttk.Entry(settings, textvariable=self.callback, state="readonly", style="Field.TEntry",
                  font=("Consolas",9), width=56).grid(row=1, column=1, sticky="ew")
        ttk.Button(settings, text="复制回调", style="Quiet.TButton",
                   command=self.copy_callback).grid(row=1,column=2,sticky="e",padx=(10,0))
        self.summary = tk.StringVar()
        self.describe()
        theme.label(settings,"公共模型").grid(row=2,column=0,sticky="w",pady=(8,0))
        theme.label(settings,textvariable=self.summary,color=theme.MUTED).grid(
            row=2,column=1,columnspan=2,sticky="w",pady=(8,0))
        if not self.host:
            box = tk.Frame(settings,bg=theme.PANEL)
            box.grid(row=4,column=0,columnspan=3,sticky="ew")
            box.columnconfigure((0, 1), weight=1, uniform="credentials")
            toggle = ttk.Checkbutton(settings,text="独立部署凭据", variable=self.more,
                                     style="Panel.TCheckbutton",
                                     command=lambda: box.grid() if self.more.get() else box.grid_remove())
            toggle.grid(row=3,column=0,columnspan=3,sticky="w",pady=(8,2))
            self.inputs.append(toggle)
            credential_fields = (
                ("GitHub Client ID", "从 OAuth 应用页面复制 Client ID", "OAuth 应用页面获取", "https://github.com/settings/developers"),
                ("Client Secret", "在 OAuth 应用中生成密钥", "OAuth 应用页面获取", "https://github.com/settings/developers"),
                ("OpenRouter Key", "可选，填写公共 OpenRouter Key", "创建 OpenRouter Key", "https://openrouter.ai/settings/keys"),
                ("智谱 GLM Key", "可选，填写公共智谱 Key", "创建智谱 Key", "https://open.bigmodel.cn/usercenter/proj-mgmt/apikeys"),
                ("维护者 GitHub 登录名（可选）", "例如 alice,bob，填写 GitHub 用户名", "查看我的 GitHub", "https://github.com/settings/profile"),
            )
            self.placeholder_refresh = []
            for index, (title, example, link_text, link_url) in enumerate(credential_fields):
                field = tk.Frame(box,bg=theme.PANEL)
                field.grid(row=index//2,column=index%2,sticky="ew",padx=(0,8),pady=(0,3))
                field_heading = tk.Frame(field, bg=theme.PANEL)
                field_heading.pack(fill="x")
                theme.label(field_heading,title,size=9).pack(side="left")
                ttk.Button(field_heading, text=link_text, style="Link.TButton",
                           command=lambda url=link_url: webbrowser.open(url)).pack(side="right")
                entry = ttk.Entry(field,style="Field.TEntry",show="•" if index in (1,2,3) else "")
                entry.pack(fill="x")
                if index in (0,4):
                    key = FIELDS[0] if index == 0 else "MAINTAINER_GITHUB_LOGINS"
                    entry.insert(0,self.cfg.get(key,""))
                key = (*FIELDS, "MAINTAINER_GITHUB_LOGINS")[index]
                if index in (1, 2, 3) and self.cfg.get(key):
                    example = "已保存密钥，留空沿用"
                self.placeholder_refresh.append(theme.add_placeholder(entry, example))
                self.fields.append(entry)
                self.inputs.append(entry)
            theme.label(box,"GitHub 登录名填写个人主页地址中的用户名。\n密钥保存在当前 Windows 账号中。",
                        size=9,color=theme.MUTED).grid(row=2,column=1,sticky="w")
            if not self.more.get():
                box.grid_remove()

        foot = tk.Frame(root, bg=theme.PAGE)
        foot.pack(fill="x", padx=24, pady=(0, 17))
        self.notice = theme.label(foot,textvariable=self.note,size=9,color=theme.MUTED,
                                  wraplength=650,padx=10,pady=8)
        self.notice.pack(fill="x",pady=(0,8))
        self.address = ttk.Entry(foot,textvariable=self.link,state="readonly",
                                 style="Field.TEntry",font=("Consolas",10))
        self.go = ttk.Button(foot,text="启动完整服务",style="Primary.TButton",command=self.launch)
        self.go.pack(side="left")
        self.open = ttk.Button(foot,text="打开网页",style="Quiet.TButton",state="disabled",
                               command=lambda: self.open_site(self.link.get()))
        self.open.pack(side="left",padx=8)
        self.end = ttk.Button(foot,text="停止",style="Quiet.TButton",state="disabled",command=self.cancel)
        self.end.pack(side="right")
        root.protocol("WM_DELETE_WINDOW",self.close)
        if not testing:
            root.after(100,self.poll)
            self.begin("connect", self.stop)

    @staticmethod
    def status_row(parent, name, value):
        row = tk.Frame(parent,bg=theme.PANEL)
        row.pack(fill="x",pady=3)
        theme.label(row,name,size=9).pack(side="left")
        badge = theme.label(row,value,size=9,padx=7,pady=3)
        Window.badge(badge,value,"idle")
        badge.pack(side="right")
        return badge

    @staticmethod
    def badge(widget, text, tone):
        background, foreground = theme.TONES[tone]
        widget.config(text=text,bg=background,fg=foreground)

    def copy_callback(self):
        if self.callback.get():
            self.root.clipboard_clear()
            self.root.clipboard_append(self.callback.get())
            self.note.set("已复制 OAuth 回调地址。")

    def describe(self):
        names = [name for name,key in zip(("OpenRouter","智谱 GLM"),FIELDS[2:]) if self.cfg.get(key)]
        source = "env.online" if self.host else "本机加密配置"
        self.summary.set(source + "   ·   " + ("  +  ".join(names) or "未配置，使用个人模型连接"))

    def launch(self):
        if self.config_error:
            return self.note.set("无法读取原配置，请恢复配置文件后重新打开，已阻止覆盖。")
        if not self.url:
            return self.begin("connect", self.stop)
        values = self.cfg.copy()
        mode = MODES[self.mode.get()][0]
        if self.hybrid_v3.get():
            if mode != "model":
                return self.note.set("启用 Hybrid V3 时请选择 Model 模式。")
            values["RETRIEVAL_RANKING_STRATEGY"] = "hybrid_v3"
        elif values.get("RETRIEVAL_RANKING_STRATEGY") == "hybrid_v3":
            values["RETRIEVAL_RANKING_STRATEGY"] = "hybrid_v2"
        if not self.host and self.more.get():
            for key, entry in zip((*FIELDS,"MAINTAINER_GITHUB_LOGINS"), self.fields):
                if entry.get().strip() or key=="MAINTAINER_GITHUB_LOGINS":
                    values[key]=entry.get().strip()
        try:
            check_credentials(values)
            mismatch = values.get("GITHUB_CALLBACK_URL") != self.url + CALLBACK
            prompt = self.url + "\n网页将向公网开放。"
            if any(values.get(key, "").strip() for key in FIELDS[2:]):
                prompt += "\nGitHub 登录用户可使用配置的公共模型额度。"
            else:
                prompt += "\n登录后请在个人中心添加自己的模型连接。"
            if mismatch:
                prompt += "\n当前回调地址与已保存配置不同或首次使用，请先复制并登记到 GitHub OAuth App。"
            if not messagebox.askokcancel("已登记回调并开启公网服务？", prompt):
                return
            if not self.host:
                values["GITHUB_CALLBACK_URL"] = self.url + CALLBACK
                values["AGENT_DECISION_MODE"] = MODES[self.mode.get()][0]
                save_profile(values)
                for entry, refresh in zip(self.fields[1:4], self.placeholder_refresh[1:4]):
                    entry.delete(0,"end")
                    refresh()
            self.cfg = values
            self.describe()
        except (OSError, ValueError) as error:
            return self.note.set(str(error) if type(error) is ValueError else "无法写入本机加密配置。")
        self.begin("run", mode, self.store, self.url, values, self.data, self.stop)

    def begin(self, action, *args):
        self.busy = True
        self.action = action
        self.stop.clear()
        self.notice.config(bg=theme.PAGE,fg=theme.MUTED)
        self.detect.config(state="disabled")
        if action != "run":
            self.url = ""
            self.callback.set("")
        self.note.set("正在加载服务并检查课程库…")
        for item in [self.go, *self.inputs]:
            item.config(state="disabled")
        if action == "connect":
            self.badge(self.connection,"连接中","busy")
            self.note.set("正在连接 Tailscale。首次登录时请留意浏览器。")
        else:
            self.badge(self.funnel,"准备中","busy")
        self.end.config(state="normal")
        threading.Thread(target=worker, args=(self.events, action, *args), kwargs={"evaluation": self.evaluation}, daemon=True).start()

    def open_site(self, address):
        webbrowser.open(self.evaluation.browser_url(address) if self.evaluation else address)

    def cancel(self):
        self.stop.set()
        self.note.set("正在停止服务…")
        self.end.config(state="disabled")

    def close(self):
        if not self.busy:
            self.root.destroy()
        else:
            self.closing = True
            self.cancel()

    def poll(self):
        while not self.events.empty():
            kind, value = self.events.get()
            if kind == "done":
                self.busy = False
                if self.closing:
                    return self.root.destroy()
                self.link.set("")
                self.address.pack_forget()
                self.detect.config(state="normal")
                self.open.config(state="disabled")
                self.end.config(state="disabled")
                for item in [self.go, *self.inputs]:
                    item.config(state="normal")
                if self.resume_p23 and self.action == "connect" and self.url and not self.stop.is_set():
                    self.resume_p23 = False
                    self.begin("run", "rule", self.store, self.url, self.cfg, self.data, self.stop)
                elif self.stop.is_set():
                    if self.action == "connect":
                        self.badge(self.connection,"待连接","idle")
                        self.note.set("已取消连接。")
                    else:
                        self.badge(self.funnel,"待启动","idle")
                        self.note.set("服务已停止。")
            elif self.stop.is_set():
                continue
            elif kind == "domain":
                self.url = value
                self.callback.set(value + CALLBACK)
                self.badge(self.connection,"已连接","ok")
                self.note.set("设备已连接，可以启动完整服务。")
            elif kind == "ready":
                address, count, providers = value
                self.link.set(address)
                self.address.pack(fill="x",before=self.go,pady=(0,8))
                self.badge(self.funnel,"已验证","ok")
                self.open.config(state="normal")
                self.note.set(f"运行中  ·  {count} 门课程  ·  可选模型 OpenRouter {providers[0]} / GLM {providers[1]}")
                self.open_site(address)
            else:
                if kind == "error":
                    badge = self.connection if self.action == "connect" else self.funnel
                    self.badge(badge,"待处理","error")
                    self.notice.config(bg=theme.TONES["error"][0],fg=theme.TONES["error"][1])
                self.note.set(value)
        self.root.after(100, self.poll)


def smoke(root, *, host=False):
    root.withdraw()
    report = Path.cwd() / "desktop-smoke.txt"
    try:
        Window(root, testing=True)
        root.update()
        with tempfile.TemporaryDirectory() as folder:
            data = Path(folder)
            cfg = dict(zip(FIELDS, ["selfcheck", "sample", "", ""]))
            save_profile(cfg,data)
            assert profile(data)==cfg
            store = (HOME if host else ASSETS) / "corpus-store"
            url = "https://selfcheck.example.ts.net"
            with socket.socket() as sock:
                sock.bind(("127.0.0.1",0))
                local = "http://127.0.0.1:" + str(sock.getsockname()[1])
                server, thread = start_api(sock,"model",store,url,cfg,data)
                try:
                    info = ready(server,thread,local,threading.Event())
                    oauth_probe(local,url)
                    gateway = server.config.app.state.retrieval
                    result = gateway.search(["algorithm_design_and_analysis"],"算法时间复杂度")
                    assert len(result.sources) > 0
                    assert info["capabilities"]["platform_credential_configured"] is False
                    assert info["capabilities"]["byok"] is True
                    report.write_text("OK courses={} sources={} dimensions={} OAuth=302 BYOK=enabled no-platform-key DPAPI=ok".format(
                        info["local_corpus_retrieval_available_course_count"], len(result.sources),
                        gateway.embedding.dimensions),encoding="utf8")
                finally:
                    server.should_exit = True
                    thread.join(10)
    except BaseException:
        report.write_text(traceback.format_exc(),encoding="utf8")
        raise SystemExit(1)
    finally:
        root.destroy()


def desktop_root():
    # Use physical coordinates and crisp text on scaled Windows displays.
    try:
        ctypes.windll.user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))
    except AttributeError:
        pass
    return tk.Tk()


if __name__ == "__main__":
    root = desktop_root()
    root.withdraw()
    if FROZEN:
        startup = StartupSplash(root, ROOT)
    if "--smoke" in sys.argv or "--host-smoke" in sys.argv:
        if FROZEN:
            startup.abort()
        smoke(root, host="--host-smoke" in sys.argv)
    else:
        if not FROZEN:
            startup = StartupSplash(root)

        def initialize():
            try:
                startup.stage(1)
                evaluation = None
                frozen_dev = next((s.split("=", 1)[1] for s in sys.argv if s.startswith("--p25-from=")), None)
                if not FROZEN and ("--p23" in sys.argv or frozen_dev is not None):
                    if frozen_dev is not None and "--p23" in sys.argv:
                        raise ValueError("Select only one evaluation stage")
                    sys.path[:0] = [str(ROOT), str(ROOT / "api/src")]
                    from p23 import DesktopEvaluation
                    evaluation = DesktopEvaluation(
                        HOME, full="--full-dev" in sys.argv, frozen_dev=frozen_dev,
                        resume=next((s.split("=", 1)[1] for s in sys.argv if s.startswith("--resume-dev=")), None),
                        model="glm-4-flash-250414" if "--glm4-flash" in sys.argv else "glm-4.7-flash",
                    )
                Window(root, evaluation=evaluation, startup=startup)
                root.update_idletasks()
                x = max(0, (root.winfo_screenwidth() - root.winfo_reqwidth()) // 2)
                y = max(0, (root.winfo_screenheight() - root.winfo_reqheight()) // 2)
                root.geometry(f"+{x}+{y}")
                def on_map(event):
                    if event.widget is root:
                        root.unbind("<Map>", map_binding)
                        startup.ready()

                map_binding = root.bind("<Map>", on_map, add="+")
                root.deiconify()
            except Exception:
                startup.abort()
                root.destroy()
                raise

        root.after_idle(initialize)
        root.mainloop()

