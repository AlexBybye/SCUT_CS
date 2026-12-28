# SCUT SENIOR HARNESS Windows 完整服务

## 访问已有服务

如果维护者已启动服务，直接使用维护者分享的 HTTPS 地址，通过 GitHub 登录。使用平台公共模型不需要拿到维护者的 Key，也不用在访问端安装 Tailscale。个人模型连接在登录后的设置中管理。不要把私人密钥填入启动器的平台配置。

## 自己开服

1. 在 Windows x64 上双击 SCUT-Senior-Harness-BYOK.exe。单文件解包、读取本地配置和创建启动器窗口时会显示离线闪屏。启动器就绪后即可继续操作。
2. 未安装 Tailscale 时，使用窗口中的[安装](https://tailscale.com/download/windows)和[注册](https://login.tailscale.com/start)入口。安装登录完成后重新打开启动器。程序自动检测服务、尝试启动及连接。系统可能要求允许启动 Windows 服务，浏览器可能要求登录或设备批准。连接后会显示当前设备的 HTTPS 地址和回调地址。
3. 独立开服者在 [GitHub OAuth Apps](https://github.com/settings/developers) 创建应用。Homepage URL 填设备 HTTPS 地址，Authorization callback URL 粘贴启动器复制的完整回调地址。更换设备或域名后需要重新登记。
4. 在独立部署配置填写 GitHub Client ID 和 Client Secret。OpenRouter 和智谱 GLM 平台密钥为可选项，不填写时登录后在个人中心添加自己的模型连接。维护者 GitHub 登录名用英文逗号分隔。登录用户可使用公共额度，务必只配置允许共享的 Key。
5. 选择决策基线，点击「启动完整服务」，核对回调和公网访问提示。Funnel 首次使用可能需要浏览器授权、管理员许可、MagicDNS 和 HTTPS。如果旧启动脚本留下了指向 127.0.0.1:5173 的后台 Funnel，启动器会接用这个入口。若旧版服务仍占用 5173，请先停止旧版服务。其他占用 HTTPS 443 的路由会显示冲突。
6. 课程检索、网页、OAuth 跳转、Funnel 路由与公网 HTTPS 回查通过后自动打开页面。登录 GitHub 后可使用问答、课程检索、个人模型连接和账号功能。模型数表示目录可选状态，供应商额度及实际响应以调用结果为准。停止或关闭窗口会结束本次服务及本次创建的前台隧道。接用的后台 Funnel 会保留，等待下次启动。

## 数据与基线

- 独立部署的 Windows 账号使用 DPAPI 保存配置和自动生成的 BYOK 主密钥。文件位于 %LOCALAPPDATA%\SCUT-Senior 下的 host.dpapi 和 online.db。不要单独删除加密配置，也不要把配置和数据库发给他人。新机器需要独立配置，无法直接使用另一台主机的密钥。
- 项目主机将 EXE 放在项目 .local 目录，使用同目录 env.online、online.db 和 corpus-store。启动器按白名单读取 GitHub、维护者、BYOK、OpenRouter、智谱和基线配置，不执行配置脚本，不改写 env.online。不要与旧启动脚本同时使用同一数据库。仅分享 HTTPS 地址即可让其他人使用本机公共模型。
- EXE 内含打包时的已激活课程语料、向量索引、BGE 中文向量模型、BGE ONNX 重排模型及 CPU ONNX Runtime，独立部署时自动读取，无需手动提供向量库路径。EXE 携带的是构建时的课程库快照，课程库更新后需要重新打包。课程资料可从 EXE 提取，仅向有权获取这些资料的人转发。独立包不附带任何主机账号、平台凭据、用户数据库。
- 四种模式对应 SCUT_SENIOR_AGENT_DECISION_MODE。新配置默认 Model，旧配置保留原选择。源码启动器附加 --study 可预选 Model。检索默认使用 Hybrid V2。需要本地语义重排时，选择 Model 并勾选 Hybrid V3。单课复习对话每轮最多一次规划、一次回答，澄清可提前结束。Rule 省去模型规划，Deterministic 按固定规则选择补查，Shadow 保留规则路径。更换模式前先停止服务。
- 保留项目现有安全检查。开发运行环境支持真实身份、模型、数据库和 HTTPS 分享，项目自身尚未开放 production 启动。

## 构建与验证

在 apps/scut-senior 下使用带 Tk 的 Python 3.12 x64。准备 .local/corpus-store、.local/models/bge-small-zh-v1.5 和 .local/models/bge-reranker-base，确认课程和模型可分发。重排模型版本、来源和校验值见 resources/retrieval/bge-reranker-base/manifest.json。构建脚本只收集激活版本课程、向量、模型和运行所需静态文件。

```powershell
uv sync --project api --extra onnx --extra dev
uv pip install --python api/.venv/Scripts/python.exe pyinstaller==6.22.3
npm.cmd --prefix web ci
npm.cmd --prefix web run build
api/.venv/Scripts/python.exe -B scripts/desktop/test_launcher.py
api/.venv/Scripts/python.exe scripts/desktop/build.py
```

独立产物为 .local/desktop/SCUT-Senior-Harness-BYOK.exe。附加 --host-only 可构建使用项目本地资源的 SCUT-Senior-Harness-Launcher.exe。运行参数 --smoke 在临时数据库上自检并将结果写入工作目录的 desktop-smoke.txt。该检查不启动 Tailscale，不测试实际模型推理接口或真实 GitHub 账号授权。
