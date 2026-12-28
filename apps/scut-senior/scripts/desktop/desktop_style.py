"""Desktop controls styled with the study assistant's light theme."""
import tkinter as tk
from tkinter import ttk

PAGE = "#f4f2ec"
PANEL = "#faf8f3"
RAISED = "#ffffff"
SUNKEN = "#ebe7dd"
TEXT = "#221f19"
MUTED = "#6a655b"
LINE = "#e2ddd2"
ACCENT = "#3a5a8c"
HOVER = "#2d4770"
WASH = "#e4ebf4"
FONT = "Microsoft YaHei UI"
TONES = {
    "idle": (SUNKEN, MUTED),
    "busy": (WASH, ACCENT),
    "ok": ("#e2efe5", "#23503b"),
    "error": ("#fae4e2", "#7c2f39"),
}


def label(parent, text="", *, size=10, bold=False, color=TEXT, **kwargs):
    return tk.Label(parent, text=text, font=(FONT, size, "bold" if bold else "normal"),
                    fg=color, bg=parent.cget("bg"), anchor="w", justify="left", **kwargs)


def section(parent):
    return tk.Frame(parent, bg=PANEL, padx=18, pady=12,
                    highlightthickness=1, highlightbackground=LINE)


def add_tooltip(widget, text):
    """Give icon-only header links a pointer and keyboard-focus label."""
    popup = None

    def hide(*_):
        nonlocal popup
        if popup is not None:
            popup.destroy()
            popup = None

    def show(*_):
        nonlocal popup
        if popup is not None:
            return
        popup = tk.Toplevel(widget)
        popup.wm_overrideredirect(True)
        popup.wm_geometry(f"+{widget.winfo_rootx()}+{widget.winfo_rooty() + widget.winfo_height() + 4}")
        tk.Label(popup, text=text, bg=RAISED, fg=TEXT, font=(FONT, 9),
                 padx=7, pady=4, highlightthickness=1,
                 highlightbackground=LINE).pack()

    widget.bind("<Enter>", show, add="+")
    widget.bind("<FocusIn>", show, add="+")
    widget.bind("<Leave>", hide, add="+")
    widget.bind("<FocusOut>", hide, add="+")
    widget.bind("<ButtonPress>", hide, add="+")
    widget.bind("<Destroy>", hide, add="+")


def configure(root):
    root.configure(bg=PAGE)
    root.option_add("*Font", f"{{{FONT}}} 10")
    style = ttk.Style()
    style.theme_use("clam")
    style.configure(".", font=(FONT, 10), foreground=TEXT)
    images = []

    def rounded(fill, edge):
        side = 17
        image = tk.PhotoImage(width=side, height=side)
        for y in range(side):
            for x in range(side):
                dx = max(5-x, x-11, 0)
                dy = max(5-y, y-11, 0)
                distance = dx*dx + dy*dy
                if distance <= 25:
                    image.put(edge if distance > 16 or x in (0,16) or y in (0,16) else fill, (x,y))
        images.append(image)
        return image

    for name, states, colors in (
        ("Primary.TButton", (("disabled", SUNKEN, LINE), ("active", HOVER, HOVER)),
         (ACCENT, ACCENT, "white")),
        ("Quiet.TButton", (("disabled", PANEL, LINE), ("active", WASH, ACCENT)),
         (PANEL, LINE, TEXT)),
        ("Mode.TRadiobutton", (("selected", WASH, ACCENT), ("active", RAISED, ACCENT)),
         (PANEL, LINE, TEXT)),
    ):
        element = name + ".surface"
        fill, edge, fg = colors
        style.element_create(element, "image", rounded(fill,edge),
                             *((state,rounded(face,border)) for state,face,border in states),
                             border=6, sticky="nsew")
        style.layout(name, [(element, {"sticky": "nsew", "children": [
            ("Button.padding", {"sticky":"nsew", "children":[
                ("Button.focus", {"sticky":"nsew", "children":[("Button.label", {"sticky":"nsew"})]})
            ]})
        ]})])
        style.configure(name, padding=(11,6), foreground=fg, background=PANEL)
        style.map(name, foreground=[("disabled",MUTED)])
    style.configure("Link.TButton", padding=(2,4), foreground=ACCENT, background=PANEL,
                    borderwidth=0, relief="flat", focusthickness=1)
    style.map("Link.TButton", background=[("active",WASH)])
    style.configure("Social.Link.TButton", padding=(5,4), foreground=TEXT, background=PANEL,
                    borderwidth=0, relief="flat", focusthickness=1)
    style.map("Social.Link.TButton", background=[("active",WASH), ("focus",WASH)])
    style.configure("Field.TEntry", padding=(8,4), background=RAISED,
                    fieldbackground=RAISED, bordercolor=LINE, lightcolor=LINE, darkcolor=LINE)
    style.map("Field.TEntry", fieldbackground=[("readonly",RAISED)])
    style.configure("Panel.TCheckbutton", background=PANEL)
    root.launcher_style_images = images


def add_placeholder(entry, text):
    """Show a hint without putting it into the entry's value."""
    hint = tk.Label(entry, text=text, bg=RAISED, fg="#948d7f",
                    font=(FONT, 9), anchor="w", cursor="xterm")
    hint.place(x=10, rely=0.5, anchor="w")
    hint.bind("<Button-1>", lambda event: entry.focus_set())

    def refresh(*_):
        if entry.get() or entry.focus_get() is entry:
            hint.place_forget()
        else:
            hint.place(x=10, rely=0.5, anchor="w")

    entry.bind("<FocusIn>", refresh, add="+")
    entry.bind("<FocusOut>", refresh, add="+")
    entry.bind("<KeyRelease>", refresh, add="+")
    entry.bind("<<Paste>>", lambda event: entry.after_idle(refresh), add="+")
    refresh()
    return refresh
