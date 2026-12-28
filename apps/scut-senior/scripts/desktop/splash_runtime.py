"""Report real launcher milestones to the offline startup window."""
from pathlib import Path
from tkinter import TclError


class StartupSplash:
    def __init__(self, root, bundle_dir=None):
        self.root = root
        self.phase_file = bundle_dir / ".harness-startup" if bundle_dir else None
        self.window = None
        if bundle_dir is not None:
            return

        desktop = Path(__file__).resolve().parent
        art = desktop / "splash_art"
        try:
            assets = tuple(
                value for name in ("atmosphere", "yb", "title", "flare", "spark")
                for value in (name, (art / f"{name}.png").read_bytes())
            )
            root.tk.call("source", str(desktop / "splash.tcl"))
            self.window = root.tk.call("toplevel", ".harness_splash")
            geometry = root.tk.call(
                "::harnessSplash::center", 0, 0, root.winfo_screenwidth(), root.winfo_screenheight()
            )
            root.tk.call("::harnessSplash::open", self.window, assets, "", "", geometry)
        except (OSError, TclError):
            if self.window is not None:
                root.tk.call("destroy", self.window)
                self.window = None

    def stage(self, number):
        try:
            if self.phase_file is not None:
                self.phase_file.write_bytes(str(number).encode("ascii"))
            elif self.window is not None:
                self.root.tk.call("::harnessSplash::startupStage", number)
        except (OSError, TclError):
            pass

    def ready(self):
        if self.phase_file is not None:
            self.stage(3)
        elif self.window is not None:
            self.stage(3)
            self.root.tk.call("::harnessSplash::finish", 1)

    def abort(self):
        if self.phase_file is not None:
            self.stage(4)
        elif self.window is not None:
            self.root.tk.call("::harnessSplash::finish", 0)
