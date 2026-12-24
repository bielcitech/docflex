"""Animations fluides : défilement, zoom, fondus, pastilles (pytest-qt, sans fenêtre visible)."""

import pytest
from PySide6.QtCore import Qt

from docflex.ui import motion
from tests.test_annotate_ui import reader  # noqa: F401  (fixture partagée)
from tests.test_ui import window  # noqa: F401


@pytest.fixture
def animated():
    motion.set_enabled(True)
    yield
    motion.set_enabled(None)


def test_animations_end_at_once_when_reduced():
    motion.set_enabled(False)
    try:
        values = []
        assert motion.tween(None, 200, 0.0, 1.0, values.append, lambda: values.append("fin")) is None
        assert values == [1.0, "fin"]
    finally:
        motion.set_enabled(None)


def test_smooth_scroll_to_page_and_rapid_next(reader, qtbot, animated):
    canvas = reader.canvas
    bar = canvas.verticalScrollBar()
    start = bar.value()
    canvas.go_to(2, animated=True)
    assert canvas._scroll_anim is not None and canvas.target_page == 2
    qtbot.wait(60)
    assert start < bar.value()  # en route
    qtbot.waitUntil(lambda: canvas._scroll_anim is None, timeout=2000)
    assert canvas.current_page == 2
    canvas.go_to(0, animated=True)
    canvas.go_to(canvas.target_page + 1, animated=True)  # « suivante » pendant le glissement : depuis la cible
    assert canvas.target_page == 1
    qtbot.waitUntil(lambda: canvas._scroll_anim is None, timeout=2000)
    assert canvas.current_page == 1


def test_wheel_interrupts_smooth_scroll(reader, qtbot, animated):
    canvas = reader.canvas
    canvas.go_to(2, animated=True)
    canvas._stop_scroll()  # ce que fait la molette
    assert canvas._scroll_anim is None


def test_animated_zoom_renders_once_at_the_end(reader, qtbot, animated):
    canvas = reader.canvas
    canvas.set_zoom(1.0)
    reader.canvas.zoom_by(2.0, animated=True)
    assert canvas._zoom_anim is not None
    canvas.zoom_by(1.5, animated=True)  # deux clics rapprochés : les facteurs s'ajoutent
    assert canvas._zoom_target == pytest.approx(3.0)
    qtbot.waitUntil(lambda: canvas._zoom_anim is None, timeout=2000)
    assert canvas.zoom == pytest.approx(3.0, abs=1e-3)  # écarts < 1e-4 ignorés par set_zoom
    reader._choose_zoom("width", animated=True)
    qtbot.waitUntil(lambda: canvas._zoom_anim is None, timeout=2000)
    assert canvas.fit == "width" and canvas.zoom == pytest.approx(canvas._fit_zoom(), abs=1e-3)


def test_segment_pill_slides(reader, qtbot, animated):
    mode = reader.mode
    qtbot.wait(50)  # première peinture : position de départ de la pastille
    qtbot.mouseClick(mode._buttons["edit"], Qt.LeftButton)
    assert mode._anim is not None
    qtbot.waitUntil(lambda: mode._anim is None, timeout=2000)
    assert mode.value() == "edit" and mode._pill is None


def test_views_crossfade_and_menu_indicator_follows(window, qtbot, animated):
    window.show()  # une fenêtre cachée change de vue sans fondu
    qtbot.waitExposed(window)
    qtbot.wait(50)
    window.show_view("tools")
    veils = [w for w in window.stack.children() if type(w).__name__ == "QLabel"]
    assert veils  # l'ancienne vue s'efface par-dessus la nouvelle
    assert window.stack.currentWidget().findChild(type(window.views["tools"])) is window.views["tools"]
    qtbot.waitUntil(lambda: window._nav_anim is None, timeout=2000)
    qtbot.wait(300)
    assert window.nav_indicator.geometry() == window.nav_buttons["tools"].geometry()
    assert not [w for w in window.stack.children() if type(w).__name__ == "QLabel" and w.isVisible()]
