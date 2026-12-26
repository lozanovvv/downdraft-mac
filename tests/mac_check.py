"""Проверка на настоящем Mac: python tests/mac_check.py"""
import os
import sys
import threading
import time
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
bad = []
# by lozanovvv_


def check(name, hard=True):
    def run(fn):
        try:
            print("ok  ", name, "|", str(fn())[:400], flush=True)
        except Exception as e:
            print("FAIL" if hard else "skip", name, "|", repr(e)[:300], flush=True)
            if hard:
                traceback.print_exc()
                # by lozanovvv_
                bad.append(name)
    return run


from downdraft import app, config, ears, eyes, mac, mouth, ui, win  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

assert win is mac
qt = QApplication([])

# by lozanovvv_

def pump(s):
    end = time.monotonic() + s
    while time.monotonic() < end:
        qt.processEvents()
        time.sleep(0.005)


@check("permissions")
def _():
    # by lozanovvv_
    return "trusted", not mac.guarded(), "screen", bool(mac.Q.CGPreflightScreenCaptureAccess())


@check("apps")
def _():
    mac.load_apps()
    assert mac.find_app("калькулятор")[0] == "Calculator" and mac.find_app("файндер")
    return len(mac._apps), mac.find_app("настройки")


# by lozanovvv_
@check("keys")
def _():
    for k in ("cmd+shift+4", "ctrl+c", "f8", "num5", "/", "volumeup", "alt+tab"):
        mac.parse_keys(k)


@check("clipboard")
def _():
    mac.set_clipboard("проверка")
    assert mac.clipboard_text() == "проверка"
# by lozanovvv_


@check("windows")
def _():
    mac.open_target("textedit")
    pump(6)
    return mac.monitor_rect(), mac.cursor(), mac.foreground(), [w.title for w in mac.windows()]


@check("look")
# by lozanovvv_
def _():
    eyes.start()
    began = time.monotonic()
    v = eyes.look()
    assert v.size[0] > 500
    from downdraft import mac_eyes
    found = mac_eyes.scan([mac.foreground().hwnd], 5)
    assert len(found) > 5 and len(v.elements) > 3, (found[:5], v.text())
    return v.size, v.monitor, v.exe, round(time.monotonic() - began, 2), v.text()[:300]

# by lozanovvv_

@check("capture window")
def _():
    w = mac.windows()[0]
    got = mac.capture(w.hwnd)
    assert got and len(got[2]) == got[0] * got[1] * 4
    return got[:2]


@check("type into TextEdit")
# by lozanovvv_
def _():
    if mac.guarded():
        return "no accessibility here"
    w = next(w for w in mac.windows() if "TextEdit" in w.title)
    assert mac.focus(w.hwnd)
    mac.press("cmd+n")
    pump(2)
    for ch in "привет ":
        mac.type_char(ch)
        time.sleep(0.03)
    # by lozanovvv_
    mac.set_clipboard("из буфера")
    mac.press("cmd+v")
    mac.press("t")
    pump(1)
    v = eyes.look()
    texts = [(e.kind, e.value or e.name) for e in v.elements if e.kind == "Edit"]
    assert any("привет" in t.lower() and "из буфера" in t for _, t in texts), texts
    return texts


# by lozanovvv_
@check("mouse")
def _():
    if mac.guarded():
        return "no accessibility here"
    mac.move(300, 300)
    pump(0.2)
    x, y = mac.cursor()
    assert abs(x - 300) < 3 and abs(y - 300) < 3, (x, y)
    return x, y

# by lozanovvv_

@check("whole app")
def _():
    config.BASE = Path("/tmp/downdraft-check")
    config.FILE = config.BASE / "config.json"
    config.setup_logging()
    app.Brain.start = lambda self: None
    ears.Recognizer.load = lambda self: None
    mouth.Mouth.run = lambda self: None
    ears.Ears.open = lambda self: self.listening.set()
    # by lozanovvv_
    config.set_autostart = lambda on: None
    a = app.App()
    pump(1)
    a.panel.near = True
    a.panel.refresh()
    pump(0.5)
    a.panel._arrow()
    pump(1)
    assert a.panel.isVisible() and len(a.panel.rows) >= 8
    r = eyes.own["panel"]
    # by lozanovvv_
    inside = mac.is_own((r[0] + r[2]) / 2, r[1] + 60)
    outside = mac.is_own(r[0] - 200, r[3] + 200)
    assert inside and not outside
    os.system("screencapture -x /tmp/downdraft-check/screen.png")
    talks = []
    a.hooks.on_talk = talks.append
    a.hooks.on_hotkey = lambda: talks.append("hotkey")
    a.cfg["talk"] = "button"
    if not mac.guarded() and a.hooks.tap:
        old, mac._post = mac._post, lambda e: mac.Q.CGEventPost(mac.Q.kCGHIDEventTap, e)
        # by lozanovvv_
        for k in ("ctrl+shift+space",):
            mac.press(k)
        e = mac.Q.CGEventCreateKeyboardEvent(None, 61, True)
        mac.Q.CGEventSetType(e, mac.Q.kCGEventFlagsChanged)
        mac.Q.CGEventSetFlags(e, mac.Q.kCGEventFlagMaskAlternate)
        mac.Q.CGEventPost(mac.Q.kCGHIDEventTap, e)
        pump(0.5)
        mac._post = old
        assert "hotkey" in talks and True in talks, talks
    return "hooks", a.hooks.problem or "ok", talks, "panel", r
# by lozanovvv_


@check("voice piper")
def _():
    cfg = {"voice": "dmitri"}
    m = mouth.Mouth(cfg, lambda v: None, print)
    m.__class__.__init__(m, cfg, lambda v: None, print)
    return [(r, len(x)) for t in ("Готово, письмо открыто.", "The mail is open.")
            for r, x in m._sound(t)]

# by lozanovvv_

@check("voice of the system", hard=False)
def _():
    return [mouth.Mouth._mac(t)[1].shape for t in ("Mail is open.", "Готово.")]


@check("speech recognition", hard=False)
def _():
    import importlib
    import numpy as np
    # by lozanovvv_
    fresh = importlib.reload(ears)
    cfg = {"whisper": "auto", "hearing": "exact", "language": "auto"}
    r = fresh.Recognizer(cfg, print)
    box = []
    t = threading.Thread(target=lambda: box.append(r.load()), daemon=True)
    t.start()
    t.join(420)
    m = mouth.Mouth({"voice": "dmitri"}, lambda v: None, print)
    rate, audio = next(iter(m._sound("Открой почту и найди письмо от Ильи.")))
    n = int(len(audio) * 16000 / rate)
    # by lozanovvv_
    x = np.interp(np.arange(n) * rate / 16000, np.arange(len(audio)), audio).astype("f4")
    began = time.monotonic()
    return r.name, "gpu", r.gpu, r.text(x), round(time.monotonic() - began, 2)


print("failed:", bad or "nothing", flush=True)
os._exit(1 if bad else 0)
