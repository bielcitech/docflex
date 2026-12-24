"""Mentions de l'éditeur (Xenovia Labs) : fenêtre « À propos » et lien de la barre latérale."""

from PySide6.QtWidgets import QPushButton

from docflex import __version__
from docflex.about import COMPANY, copyright_line, legal_line
from docflex.app import MainWindow, create_app
from docflex.ui.about_dialog import AboutDialog


def test_company_identity():
    assert COMPANY["legal_name"] == "XENOVIA LABS SARL"
    assert COMPANY["rccm"] in legal_line()
    assert copyright_line().startswith("© 2026") and COMPANY["legal_name"] in copyright_line()


def test_about_dialog_shows_publisher_and_legal_mentions(qtbot):
    create_app([])
    dialog = AboutDialog()
    qtbot.addWidget(dialog)
    texts = " ".join(w.text() for w in dialog.findChildren(type(dialog.legal)))
    for expected in (__version__, COMPANY["legal_name"], COMPANY["rccm"], COMPANY["capital"], COMPANY["email"],
                     "xenovialabs.com", "AGPL-3.0", "github.com/bielcitech/docflex"):
        assert expected in texts, expected
    assert dialog.contact.openExternalLinks()


def test_sidebar_link_opens_about(qtbot, monkeypatch):
    create_app([])
    window = MainWindow()
    qtbot.addWidget(window)
    credit = window.sidebar.findChild(QPushButton, "creditLink")
    assert credit is not None and COMPANY["brand"] in credit.text()
    opened = []
    monkeypatch.setattr(AboutDialog, "exec", lambda self: opened.append(self) or 0)
    credit.click()
    assert len(opened) == 1 and isinstance(opened[0], AboutDialog)
