"""Rotation des pages depuis le lecteur (pytest-qt, sans fenêtre visible)."""

import pymupdf
import pytest
from PySide6.QtCore import Qt
from PySide6.QtGui import QKeySequence

from docflex.core.annotations import History, Rotation, page_specs
from tests.test_annotate_ui import reader  # noqa: F401  (fixture partagée)


def rotations(doc):
    return [page.rotation for page in doc]


def test_history_rotation_round_trip():
    doc = pymupdf.open()
    for _ in range(3):
        doc.new_page()
    doc[2].set_rotation(90)
    history = History()
    history.do(doc, Rotation(0, (0, 2), -90))
    assert rotations(doc) == [270, 0, 0]
    history.undo(doc)
    assert rotations(doc) == [0, 0, 90]
    history.redo(doc)
    assert rotations(doc) == [270, 0, 0]


def test_rotate_current_page_relayouts_and_undoes(reader):
    reader.canvas.go_to(1)
    width, height = reader.doc[1].rect.width, reader.doc[1].rect.height
    reader.rotate(90)
    assert rotations(reader.doc) == [0, 90, 0]
    assert reader.dirty and "Page 2 tournée à droite" in reader.status.text()
    page = reader.canvas.pages[1].size  # la toile suit les nouvelles dimensions
    assert (page.width(), page.height()) == pytest.approx((height, width))
    assert reader.canvas.current_page == 1  # on reste sur la page tournée
    reader.undo()
    assert rotations(reader.doc) == [0, 0, 0]
    assert reader.canvas.pages[1].size.width() == pytest.approx(width)
    reader.redo()
    assert rotations(reader.doc) == [0, 90, 0]


def test_rotate_all_pages_from_menu_and_shortcut(reader, qtbot):
    reader.rotate(-90, all_pages=True)
    assert rotations(reader.doc) == [270, 270, 270]
    assert "Toutes les pages" in reader.status.text()
    reader.canvas.setFocus()
    qtbot.keyClick(reader.canvas, Qt.Key_R, Qt.ControlModifier)  # ⌘R : page courante à droite
    assert rotations(reader.doc) == [0, 270, 270]
    reader.undo()
    reader.undo()
    assert rotations(reader.doc) == [0, 0, 0]


def test_annotations_follow_rotation_and_rotation_is_saved(reader):
    reader.canvas.select_words(0, 2, 4)
    reader.set_tool("highlight")
    before = pymupdf.Rect(page_specs(reader.doc[0])[0].rect)
    reader.rotate(90)
    shown = pymupdf.Rect(page_specs(reader.doc[0])[0].rect)  # repère affiché : tourne avec la page
    assert tuple(shown) == pytest.approx(tuple(before * reader.doc[0].rotation_matrix))
    assert reader.save() and not reader.dirty
    with pymupdf.open(reader.path) as saved:
        assert rotations(saved) == [90, 0, 0]
        assert [a.type[1] for a in saved[0].annots()] == ["Highlight"]


def test_search_hits_move_with_rotated_page(reader):
    reader.search_field.setText("lecteur")
    reader._on_search()
    shown = reader.canvas.hits[0][1]
    reader.rotate(90)
    moved = reader.canvas.hits[0][1]
    assert moved != shown and moved in pymupdf.Rect(reader.doc[0].rect)  # dans la page affichée


def test_toolbar_buttons_rotate(reader):
    tips = {btn.toolTip().split(" (")[0]: btn for btn in reader.top_bar.findChildren(type(reader.save_btn))}
    tips["Tourner la page à gauche"].click()
    assert rotations(reader.doc) == [270, 0, 0]
    assert QKeySequence("Ctrl+L").toString(QKeySequence.NativeText) in tips["Tourner la page à gauche"].toolTip()


def test_thumbnails_show_rotation_even_when_loader_finishes_later(reader, qtbot):
    reader.rotate(90, all_pages=True)
    reader._loader.wait()  # le chargeur lit le fichier, pas encore tourné
    qtbot.wait(50)
    for i in range(3):
        size = reader.thumbs.item(i).icon().pixmap(200).size()
        assert size.width() > size.height()  # paysage
