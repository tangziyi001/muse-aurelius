"""Unit tests for csair_run1 pure helpers (shred, poll_file).

Stubs the Pi-only modules (cdp, pi_helpers) so the script can be imported
on the VM. Run: python3 -m pytest test_csair_run1.py
"""
import importlib.util
import os
import sys
import types

sys.modules.setdefault("cdp", types.ModuleType("cdp"))
sys.modules["cdp"].CDPError = type("CDPError", (Exception,), {})
sys.modules["cdp"].nap = lambda *a, **k: None

_ph = types.ModuleType("pi_helpers")
_ph.PRELUDE = ""
_ph.SHOTS = "/tmp/csair_test_shots"
_ph.attach = lambda: None
_ph.mouse_click = lambda *a, **k: None
_ph.write_status = lambda name, data: None
sys.modules.setdefault("pi_helpers", _ph)

os.makedirs(_ph.SHOTS, exist_ok=True)

_spec = importlib.util.spec_from_file_location(
    "csair_run1", os.path.join(os.path.dirname(__file__), "csair_run1.py"))
run1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(run1)


def test_shred_removes_file(tmp_path):
    p = tmp_path / "otp.txt"
    p.write_text("123456")
    run1.shred(str(p))
    assert not p.exists()


def test_shred_missing_file_is_noop(tmp_path):
    run1.shred(str(tmp_path / "nope.txt"))  # must not raise


def test_poll_file_returns_content(tmp_path):
    p = tmp_path / "code.txt"
    p.write_text("  654321\n")
    assert run1.poll_file(str(p), seconds=5, interval=1) == "654321"


def test_poll_file_ignores_empty_and_times_out(tmp_path):
    p = tmp_path / "code.txt"
    p.write_text("   ")
    assert run1.poll_file(str(p), seconds=2, interval=1) is None


def test_poll_file_missing_times_out(tmp_path):
    assert run1.poll_file(str(tmp_path / "x.txt"), seconds=2, interval=1) is None
