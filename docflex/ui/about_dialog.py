"""Fenêtre « À propos de DocFlex » : version, éditeur (Xenovia Labs), mentions légales, licence et crédits."""

from __future__ import annotations

import html
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import QDialog, QFrame, QHBoxLayout, QLabel, QLayout, QVBoxLayout, QWidget

from docflex import APP_NAME, __version__
from docflex.about import COMPANY, CREDITS, LICENCE, PRODUCT_PAGE, SOURCE_CODE, copyright_line, legal_line
from docflex.ui.widgets import button, label

ICON = Path(__file__).resolve().parent / "assets" / "icon.png"
TEXT_WIDTH = 460  # largeur fixe des paragraphes : la hauteur de la fenêtre suit le texte


def _link(url: str, text: str | None = None) -> str:
    return f'<a href="{html.escape(url)}">{html.escape(text or url.removeprefix("https://"))}</a>'


def _rich(text: str, role: str | None = None) -> QLabel:
    widget = label(text, role, wrap=True)
    widget.setTextFormat(Qt.RichText)
    widget.setOpenExternalLinks(True)
    widget.setTextInteractionFlags(Qt.TextBrowserInteraction)
    return widget


def _section(title: str) -> QLabel:
    caption = label(title.upper())
    caption.setObjectName("aboutHeader")
    return caption


class AboutDialog(QDialog):
    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self.setWindowTitle(f"À propos de {APP_NAME}")
        self.setObjectName("aboutDialog")
        layout = QVBoxLayout(self)
        layout.setSizeConstraint(QLayout.SetFixedSize)
        layout.setContentsMargins(28, 26, 28, 22)
        layout.setSpacing(10)

        head = QHBoxLayout()
        head.setSpacing(14)
        logo = QLabel()
        ratio = self.devicePixelRatioF()
        pixmap = QPixmap(str(ICON)).scaled(round(56 * ratio), round(56 * ratio), Qt.KeepAspectRatio,
                                           Qt.SmoothTransformation)
        pixmap.setDevicePixelRatio(ratio)
        logo.setPixmap(pixmap)
        head.addWidget(logo)
        names = QVBoxLayout()
        names.setSpacing(2)
        title = label(APP_NAME, "title")
        names.addWidget(title)
        names.addWidget(label(f"Version {__version__} · gratuit et hors ligne", "muted"))
        head.addLayout(names)
        head.addStretch()
        layout.addLayout(head)
        layout.addSpacing(4)
        layout.addWidget(label("Lire, annoter, modifier, convertir, découper, organiser et compresser vos documents, "
                               "sans connexion : vos fichiers ne quittent jamais votre ordinateur.", wrap=True))

        line = QFrame()
        line.setObjectName("aboutRule")
        line.setFrameShape(QFrame.HLine)
        layout.addSpacing(6)
        layout.addWidget(line)
        layout.addSpacing(2)

        layout.addWidget(_section("Un produit Xenovia Labs"))
        layout.addWidget(label(COMPANY["tagline"], "muted", wrap=True))
        whatsapp = f"https://wa.me/{COMPANY['whatsapp']}"
        self.contact = _rich(
            f"{_link(COMPANY['website'])}<br>"
            f"{_link('mailto:' + COMPANY['email'], COMPANY['email'])} · "
            f"WhatsApp {_link(whatsapp, COMPANY['phone'])}<br>"
            f"{html.escape(COMPANY['city'])}"
        )
        layout.addWidget(self.contact)

        layout.addSpacing(6)
        layout.addWidget(_section("Mentions légales"))
        self.legal = label(
            f"Édité par {COMPANY['legal_name']}, {COMPANY['legal_form']}, au capital de {COMPANY['capital']}. "
            f"RCCM {COMPANY['rccm']}. Siège : {COMPANY['address']}.",
            "muted", wrap=True)
        self.legal.setTextInteractionFlags(Qt.TextSelectableByMouse)
        layout.addWidget(self.legal)

        layout.addSpacing(6)
        layout.addWidget(_section("Licence et crédits"))
        credits = " · ".join(f"{_link(url, name)} ({lic})" for name, lic, url in CREDITS)
        layout.addWidget(_rich(
            f"Logiciel libre sous licence {LICENCE} : code source sur {_link(SOURCE_CODE, 'GitHub')}. "
            f"Mises à jour sur {_link(PRODUCT_PAGE)}.<br><br>Inclut : {credits}.", "muted"))

        layout.addSpacing(10)
        foot = QHBoxLayout()
        foot.addWidget(label(copyright_line(), "muted"))
        foot.addStretch()
        close = button("Fermer", "primary", on_click=self.accept)
        close.setDefault(True)
        foot.addWidget(close)
        layout.addLayout(foot)
        for paragraph in self.findChildren(QLabel):
            if paragraph.wordWrap():
                paragraph.setFixedWidth(TEXT_WIDTH)
        self.setAccessibleDescription(legal_line())
