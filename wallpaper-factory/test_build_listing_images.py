from build_listing_images import PACKS, design_path, full_design, square_crop, W, H


def test_canvas_and_square_safe():
    img = full_design("l23-zen-minimal", 4)
    assert img.size == (W, H)
    sq = square_crop(img)
    assert sq.size == (W, W)


def test_all_designs_exist():
    for pack, cfg in PACKS.items():
        for n in [cfg["cover"], cfg["mockup"], *cfg["others"]]:
            assert design_path(pack, n).exists()
        assert len(cfg["others"]) == 7  # 1 cover + 1 mockup + 7 + 1 info = 10 slots
