import { createApp } from "vue";
// 基础样式先于组件加载，保证共享原语/令牌的级联顺序稳定。
import "./styles.css";
import App from "./App.vue";

// 注意：KaTeX（JS 与 CSS）不在此处全局引入。它只被异步加载的回答渲染视图
// （WorkflowResult → markdown.ts）消费，迭代 7.5 起按路由级随该异步块下载，
// 避免把约 75 kB gzip 的数学渲染依赖压进首屏入口包。

createApp(App).mount("#app");

// Only a local desktop launch can supply a one-use evaluation request.
// The server authenticates the regular browser session. No login or cookie handling here.
if (/^#p2[35]=[A-Za-z0-9_-]{43}$/.test(location.hash)) {
  const stage = location.hash.slice(1, 4);
  const grant = location.hash.slice(5);
  history.replaceState(history.state, "", location.pathname + location.search);
  const notice = document.createElement("div");
  notice.setAttribute("role", "status");
  notice.style.cssText = "position:fixed;z-index:10000;bottom:20px;left:20px;max-width:80vw;padding:14px 20px;background:#123c3b;color:white;border-radius:12px;box-shadow:0 3px 16px #0002";
  notice.textContent = "正在核对当前账号的评测授权…";
  document.body.append(notice);
  fetch("/api/v1/desktop/" + stage, {
    method: "POST", credentials: "same-origin", redirect: "error",
    headers: { "X-P23-Request": grant },
  }).then(response => {
    notice.textContent = response.status === 202
      ? "评测请求已接收。请保持登录和服务运行，进度与结果保存在本机。"
      : response.status === 401 ? "请在老学长登录后，从启动器再次打开网页。"
      : "评测未启动。请查看本机启动器状态。";
  }).catch(() => { notice.textContent = "无法连接评测服务，请查看本机启动器。"; });
  window.setTimeout(() => notice.remove(), 18000);
}
