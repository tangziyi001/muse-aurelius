import zipfile
from pathlib import Path

from PIL import Image

import prepare_folder_uploads as prep


def _make_jpg(path: Path, size=(1170, 2532)):
    Image.new("RGB", size, (120, 130, 140)).save(path, "JPEG")


def test_verify_folder_ok(tmp_path):
    for i in range(1, 11):
        _make_jpg(tmp_path / f"img_{i:02d}.jpg")
    r = prep.verify_folder(tmp_path)
    assert r["ok"] and r["count"] == 10 and r["all_1170x2532"]


def test_verify_folder_wrong_count(tmp_path):
    for i in range(1, 10):
        _make_jpg(tmp_path / f"img_{i:02d}.jpg")
    r = prep.verify_folder(tmp_path)
    assert not r["ok"] and r["count"] == 9


def test_verify_folder_wrong_size(tmp_path):
    for i in range(1, 11):
        _make_jpg(tmp_path / f"img_{i:02d}.jpg",
                  size=(1170, 2532) if i > 1 else (800, 800))
    r = prep.verify_folder(tmp_path)
    assert not r["ok"] and not r["all_1170x2532"]


def test_prepare_pack_roundtrip(tmp_path, monkeypatch):
    src = tmp_path / "src"
    src.mkdir()
    zpath = src / "ZenPixelWalls-L99-lockscreen.zip"
    with zipfile.ZipFile(zpath, "w") as zf:
        for i in range(1, 11):
            p = src / f"x_{i:02d}.jpg"
            _make_jpg(p)
            zf.write(p, arcname=p.name)
    monkeypatch.setattr(prep, "BASE", src)
    monkeypatch.setattr(prep, "STAGING", tmp_path / "staging")
    r = prep.prepare_pack("L99", "L99 测试")
    assert r["ok"] and r["count"] == 10
    assert len(list((tmp_path / "staging" / "L99 测试").glob("*.jpg"))) == 10
