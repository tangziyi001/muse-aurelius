import importlib.util, pathlib
spec = importlib.util.spec_from_file_location(
    "ph", pathlib.Path(__file__).with_name("dreamstime_presshold_20261220.py"))
# module imports cdp from Pi path; stub it before exec
import sys, types
sys.modules.setdefault("cdp", types.SimpleNamespace(CDP=object, nap=lambda a, b: None))
ph = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ph)

def el(text="", id="", cls="", w=300, h=60, y=200):
    return {"text": text, "id": id, "cls": cls, "w": w, "h": h, "y": y, "x": 0}

def test_prefers_press_element():
    els = [el(w=400), el(text="Press & Hold", w=200)]
    assert ph.pick_target(els)["text"] == "Press & Hold"

def test_fallback_widest_below_text():
    els = [el(w=200, y=200), el(w=350, y=300), el(w=500, y=10)]
    assert ph.pick_target(els)["w"] == 350

def test_none_when_no_candidates():
    assert ph.pick_target([el(w=50, h=10, y=0)]) is None

def test_prefers_px_captcha_id_over_message():
    els = [el(text="Press & Hold to confirm", w=530, h=48, y=294),
           el(id="px-captcha", w=530, h=100, y=371)]
    assert ph.pick_target(els)["id"] == "px-captcha"
