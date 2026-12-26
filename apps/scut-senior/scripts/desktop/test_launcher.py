"""Run with api/.venv/Scripts/python.exe scripts/desktop/test_launcher.py."""
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

import launcher as host


class LaunchTests(unittest.TestCase):
    def test_domain(self):
        state = {"BackendState": "Running", "Self": {"DNSName": "Pc.Example.ts.net."}}
        with patch.object(host, "status", return_value=state):
            self.assertEqual(host.domain(), "https://pc.example.ts.net")
            state["BackendState"] = "NeedsLogin"
            with self.assertRaises(ValueError):
                host.domain()

    def test_route(self):
        key = "pc.example.ts.net:443"
        url = "https://pc.example.ts.net"
        local = "http://127.0.0.1:25334"
        route = {"AllowFunnel": {key: True},
                 "Web": {key: {"Handlers": {"/": {"Proxy": local}}}}}
        cfg = {"Foreground": {"example": route}}
        self.assertTrue(host.has_route(cfg, url, local))
        self.assertFalse(host.has_route(cfg, url, local + "1"))
        route["AllowFunnel"][key] = False
        self.assertFalse(host.has_route(cfg, url, local))
        with self.assertRaisesRegex(ValueError,"443"):
            host.legacy_port(cfg,url)
        route["AllowFunnel"][key] = True
        route["Web"][key]["Handlers"]["/"]["Proxy"] = "http://127.0.0.1:5173"
        self.assertEqual(host.legacy_port(route,url),5173)
        self.assertEqual(host.legacy_port({"TCP":{"8443":{}}},url),0)
        self.assertEqual(host.legacy_port({},url),0)

    def test_allowlist(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/"env.online"
            path.write_text("export SCUT_SENIOR_OPENROUTER_API_KEY='public-config'\n"
                            "export SCUT_SENIOR_ZHIPU_API_KEY=glm-platform\n"
                            "export SCUT_SENIOR_PRIVATE_API_KEY=must-be-ignored\n"
                            "export SCUT_SENIOR_GITHUB_CLIENT_SECRET='secret with spaces'\n")
            self.assertEqual(host.read_config(path), {"OPENROUTER_API_KEY":"public-config",
                "ZHIPU_API_KEY":"glm-platform","GITHUB_CLIENT_SECRET":"secret with spaces"})

    def test_missing_and_connected(self):
        with patch.object(host, "find_cli", return_value=Path("missing-tailscale.exe")):
            with self.assertRaisesRegex(ValueError, "未安装"):
                host.connect(threading.Event())
        with patch.object(host, "find_cli", return_value=Path(__file__)), patch.object(
                host, "status", return_value={"BackendState":"Running","Self":{"DNSName":"pc.test.ts.net."}}
        ), patch.object(host,"start_tray") as tray, patch.object(host,"command") as command:
            self.assertEqual(host.connect(threading.Event()),"https://pc.test.ts.net")
            tray.assert_called_once()
            command.assert_not_called()

    def test_reopen_tray_after_quit(self):
        from types import SimpleNamespace
        with tempfile.TemporaryDirectory() as folder:
            cli = Path(folder)/"tailscale.exe"
            tray = cli.with_name("tailscale-ipn.exe")
            tray.touch()
            with patch.object(host,"CLI",cli), patch.object(host.subprocess,"Popen") as launch:
                outputs = [SimpleNamespace(stdout=b'INFO: No tasks'),
                           SimpleNamespace(stdout=b'"tailscale-ipn.exe","123"')]
                with patch.object(host.subprocess,"run", side_effect=outputs):
                    host.start_tray(Path(folder))
                    host.start_tray(Path(folder))
                launch.assert_called_once_with([tray], creationflags=host.NO_WINDOW)

    def test_credentials_allow_byok_only(self):
        host.check_credentials({"GITHUB_CLIENT_ID": "client", "GITHUB_CLIENT_SECRET": "secret"})
        with self.assertRaises(ValueError):
            host.check_credentials({"GITHUB_CLIENT_ID": "client"})

    def test_local_restart(self):
        from full_host import make_app
        from fastapi.testclient import TestClient
        from types import SimpleNamespace
        from urllib.parse import urlsplit, parse_qs
        with tempfile.TemporaryDirectory() as folder:
            cfg = dict(zip(host.FIELDS, ["local-id","local-secret","","local-glm-secret"]))
            data = Path(folder)
            host.save_profile(cfg, data)
            self.assertEqual(host.profile(data), cfg)
            url = "https://pc.test.ts.net"
            for mode, _ in host.MODES.values():
                app = make_app(mode, host.ASSETS/"corpus-store", url, cfg, data)
                self.assertEqual(app.state.settings.agent_decision_mode,mode)
                self.assertEqual(app.state.retrieval.embedding.dimensions,512)
                with TestClient(app, base_url=url, follow_redirects=False) as client:
                    self.assertEqual(client.get("/").status_code,200)
                    info = client.get("/api/v1/health").json()
                    self.assertTrue(info["capabilities"]["byok"])
                    self.assertNotIn("mock_vertical_slice", info["capabilities"])
                    self.assertNotIn("local-glm-secret",client.get("/api/v1/models").text)
                    redirect = client.get("/api/v1/auth/github/start")
                    args = parse_qs(urlsplit(redirect.headers["location"]).query)
                    self.assertEqual(args["redirect_uri"],[url+host.CALLBACK])
                    user = SimpleNamespace(github_id=101,login="test-account",display_name="Tester")
                    with patch.object(type(app.state.github_oauth_adapter),"authenticate",return_value=user):
                        result = client.get(host.CALLBACK,params={"code":"test","state":args["state"][0]})
                    self.assertEqual(result.status_code,303)
                    response = client.post("/api/v1/conversations",json={"course_id":"linear_algebra"})
                    self.assertEqual(response.status_code,201,response.text)


if __name__ == "__main__":
    unittest.main()
