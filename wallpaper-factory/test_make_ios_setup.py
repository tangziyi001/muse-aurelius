import make_ios_setup as m


def test_grid_count_and_unique():
    pos = m.grid_positions()
    assert len(pos) == 24 == len(m.GRID_APPS)
    assert len(set(pos)) == 24


def test_grid_no_overlap():
    pos = m.grid_positions()
    for i, (x1, y1) in enumerate(pos):
        for x2, y2 in pos[i + 1:]:
            overlap = abs(x1 - x2) < m.ICON and abs(y1 - y2) < m.ICON
            assert not overlap, (x1, y1, x2, y2)


def test_grid_inside_canvas_with_label_room():
    for x, y in m.grid_positions():
        assert 0 <= x and x + m.ICON <= m.W
        assert 0 <= y and y + m.ICON + 50 <= m.H  # icon + label fits


def test_dock_inside_canvas_and_icons_inside_dock():
    x0, y0, x1, y1 = m.DOCK
    assert 0 <= x0 < x1 <= m.W and 0 <= y0 < y1 <= m.H
    for x, y in m.dock_positions():
        assert x0 <= x and x + m.ICON <= x1
        assert y0 <= y and y + m.ICON <= y1


def test_grid_does_not_collide_with_dock():
    dock_top = m.DOCK[1]
    for x, y in m.grid_positions():
        assert y + m.ICON + 50 < dock_top
