"""Opt-in thesis evaluation for the source desktop host. Uses normal GitHub authentication."""
import hashlib
import json
import re
import secrets
import threading
import time
from pathlib import Path

from fastapi import Depends, HTTPException, Request
from scut_senior_api.thesis.review import compare, evaluate
from scut_senior_api.thesis.protocol import configuration
from scripts import thesis_run

VALIDATION_SHA = "62984151ffc023fc9b4fa8533b28dfbb38fc4dbbb54aea9542f219ae900f9cdc"
DEV_SHA = "139c78d699efa7ee0912f0c2c3ad9c1c5acde6d851828b1e7620f51c33294744"


class DesktopEvaluation:
    def __init__(self, home: Path, *, full=False, model="glm-4.7-flash", resume=None, frozen_dev=None):
        if model not in ("glm-4.7-flash", "glm-4-flash-250414"):
            raise ValueError("P23 requires a registered Flash model")
        self.model = model
        self.home = home
        self.full = full
        self.resume = resume
        self.frozen_dev = frozen_dev
        if frozen_dev is not None and (not re.fullmatch(r"[0-9]{8}-[0-9]{6}", frozen_dev)
                                       or resume is not None or full):
            raise ValueError("Select one frozen development batch for P25")
        self.stage = "p25" if frozen_dev else "p23"
        root = home / "thesis" / self.stage.upper()
        if resume is not None:
            if not re.fullmatch(r"[0-9]{8}-[0-9]{6}", resume) or not full:
                raise ValueError("Expected a full development batch id")
            self.out = root / resume
            if self.out.resolve().parent != root.resolve() or (self.out / "remaining").exists():
                raise ValueError("Invalid or already continued batch")
            prior = self.out / "first"
            a, b = evaluate(prior / "A3"), evaluate(prior / "B3")
            compare(b, a)
            if a["model_id"] != model or a["provider_id"] != "zhipu" or a["split"] != "dev":
                raise ValueError("Model or split changed")
            if hashlib.sha256((prior / "dev.json").read_bytes()).hexdigest() != a["cases_sha256"]:
                raise ValueError("First dialogue file changed")
        else:
            self.out = root / time.strftime("%Y%m%d-%H%M%S")
            self.out.mkdir(parents=True)
        self.lock = threading.Lock()
        self.grant = secrets.token_urlsafe(32)
        self.expires = time.monotonic() + 900
        self.note(f"waiting for authenticated desktop request ({self.model})")

    def note(self, message):
        with (self.out / "status.txt").open("a", encoding="utf8") as f:
            print(time.strftime("%H:%M:%S"), message, file=f)

    def browser_url(self, origin):
        with self.lock:
            return origin + "/#" + self.stage + "=" + self.grant if self.grant else origin

    def claim(self, grant):
        with self.lock:
            if (not self.grant or time.monotonic() >= self.expires
                    or not secrets.compare_digest(self.grant.encode(), grant.encode())):
                return False
            self.grant = None
            return True

    def install(self, app, require_user):
        settings = app.state.settings
        origin = settings.post_login_redirect_url.rstrip("/")

        @app.post("/api/v1/desktop/" + self.stage, status_code=202, include_in_schema=False)
        def start(request: Request, user=Depends(require_user)):
            if request.headers.get("origin") != origin or not self.claim(
                request.headers.get("x-p23-request", "")
            ):
                raise HTTPException(status_code=403)
            threading.Thread(target=self.run, args=((settings, user),), daemon=True).start()
            return {"started": True}

    def run(self, desktop):
        self.note("original GitHub session authenticated")
        try:
            raw = (self.home / "thesis/a3-dev-binding-01/followup-dev.json").read_bytes()
            if hashlib.sha256(raw).hexdigest() != DEV_SHA:
                raise ValueError("development cases changed")
            data = json.loads(raw)
            if self.frozen_dev:
                self.validation(desktop)
                self.note("finished")
                return
            first = dict(data, cases=data["cases"][:1])
            if self.resume is not None:
                if json.loads((self.out / "first/dev.json").read_bytes()) != first:
                    raise ValueError("Cannot resume another development set")
                if evaluate(self.out / "first/A3").get("protocol") != configuration(desktop[0]):
                    raise ValueError("Cannot join different pipeline versions")
                self.note("continuing after recorded first dialogue without retry")
                self.pair("remaining", dict(data, cases=data["cases"][1:]), desktop)
            elif self.pair("first", first, desktop) and self.full:
                self.pair("remaining", dict(data, cases=data["cases"][1:]), desktop)
            self.note("finished")
        except Exception as exc:
            import traceback
            frame = traceback.extract_tb(exc.__traceback__)[-1]
            self.note(f"stopped {type(exc).__name__} {Path(frame.filename).name}:{frame.lineno}")

    def validation(self, desktop):
        """No automatic transition from P23. Explicitly select a reviewed development run."""
        from scripts.thesis_review import desktop_summary

        development = self.home / "thesis/P23" / self.frozen_dev
        cases = self.home / "thesis/a3-dev-binding-01"
        summary = desktop_summary(development, cases / "followup-dev.json")
        cfg = summary["config"]
        if (not summary["common_completed_ids"] or not summary["calls"]["A3"]["model_decision"]
                or cfg["provider_id"] != "zhipu" or cfg["model_id"] != self.model
                or cfg.get("protocol") != configuration(desktop[0])):
            raise ValueError("P25 requires a compatible authenticated development pair")
        raw = (cases / "followup-validation.json").read_bytes()
        if hashlib.sha256(raw).hexdigest() != VALIDATION_SHA:
            raise ValueError("Validation set changed")
        data = json.loads(raw)
        if data["split"] != "validation":
            raise ValueError("Incorrect split")
        (self.out / "frozen.json").write_text(
            json.dumps(dict(development=self.frozen_dev, settings=cfg, validation_sha256=VALIDATION_SHA),
                       ensure_ascii=False, indent=2), "utf8")
        self.pair("validation", data, desktop, original=raw)

    def pair(self, name, data, desktop, original=None):
        folder = self.out / name
        folder.mkdir()
        sub = folder / (data["split"] + ".json")
        sub.write_bytes(original or json.dumps(data, ensure_ascii=False, indent=2).encode())
        for arm in ("B3", "A3"):
            self.note(name + " " + arm + " started")
            args = ["--cases", str(sub), "--arm", arm, "--out", str(folder / arm),
                    "--provider", "zhipu", "--model", self.model,
                    "--execute-real", "--case-retries", "0"]
            if arm == "A3":
                args += ["--observability", "apply"]
            rc = thesis_run.main(args, desktop=desktop)
            self.note(f"{name} {arm} rc={rc}")
            if rc not in (0, 1):
                return False
        result = compare(evaluate(folder / "B3"), evaluate(folder / "A3"))
        (folder / "compare.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), "utf8")
        rows = (folder / "A3/cost.jsonl").read_text("utf8").splitlines()
        good = any(c["kind"] == "model_decision" and c["success"] for c in map(json.loads, rows))
        count = len(result["common_completed_ids"])
        self.note(f"{name} common={count} decision_ok={good}")
        return good and count == len(data["cases"])
