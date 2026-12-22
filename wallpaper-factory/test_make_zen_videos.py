from make_zen_videos import VF, HERE


def test_vf_has_black_pad_and_inner_crop():
    assert "pad=1080:1920:8:8:black" in VF
    assert "crop=iw-8:ih-8:4:4" in VF


def test_ten_sources():
    assert len(list(HERE.glob("zen-minimal_L23_phone_1170x2532_*.jpg"))) == 10
