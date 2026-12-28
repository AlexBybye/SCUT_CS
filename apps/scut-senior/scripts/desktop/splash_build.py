"""Embed a Tk scene in PyInstaller's existing pre-extraction splash resource."""
from base64 import b64encode
from pathlib import Path

from PyInstaller.building.splash import Splash


DESKTOP = Path(__file__).resolve().parent
ART = DESKTOP / "splash_art"
LAYERS = ("atmosphere", "yb", "title", "flare", "spark")


class HarnessSplash(Splash):
    def generate_script(self):
        assets = " ".join(
            f"{name} {{{b64encode((ART / (name + '.png')).read_bytes()).decode('ascii')}}}"
            for name in LAYERS if name != "atmosphere"
        )
        scene = (DESKTOP / "splash.tcl").read_text(encoding="utf-8")
        script = scene + f"""
package require Tk
wm withdraw .
set assets [list atmosphere $_image_data {{*}}{{{assets}}}]
unset _image_data
lassign [list 0 0 [winfo screenwidth .] [winfo screenheight .]] x y width height
if {{[info exists _pyi_screen_geometry]}} {{
    set x $_pyi_screen_geometry(x)
    set y $_pyi_screen_geometry(y)
    set width $_pyi_screen_geometry(width)
    set height $_pyi_screen_geometry(height)
}}
# Tcl and the Python child share this private extraction directory. One byte
# reports the phase. There is no socket, service or writable install asset.
set stageFile [file join [file dirname [info library]] .harness-startup]
set ::harnessSplash::stage 0
::harnessSplash::open . $assets $stageFile exit [::harnessSplash::center $x $y $width $height]
unset assets
"""
        Path(self.script_name).write_text(script, encoding="utf-8")
        return script
