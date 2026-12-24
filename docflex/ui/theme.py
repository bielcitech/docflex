"""Couleurs et feuille de style, en clair et en sombre.

Toutes les couleurs de l'interface viennent de `TOKENS` : les widgets
référencent des noms d'objet (`objectName`) ou des propriétés dynamiques,
jamais des couleurs en dur.
"""

from __future__ import annotations

from pathlib import Path

from PySide6.QtCore import QObject, Qt, Signal
from PySide6.QtGui import QColor, QPalette
from PySide6.QtWidgets import QApplication, QGraphicsDropShadowEffect, QWidget

ASSETS = (Path(__file__).parent / "assets").as_posix()  # QSS n'accepte que des « / »

# Palette inspirée des tableaux de bord « Minimal » : gris bleutés, bleu d'accent (celui de l'icône), cartes blanches
# à ombre douce, contours à peine marqués. Les transparences de la palette d'origine (gris 500
# à 8, 16, 24 %…) sont précalculées en couleurs opaques : Qt et les icônes SVG les exigent.
TOKENS = {
    "light": {
        "bg": "#ffffff", "surface": "#ffffff", "surface2": "#f4f6f8", "border": "#e9ecee",
        "field_border": "#dce0e4", "text": "#1c252e", "muted": "#637381", "subtle": "#919eab",
        "accent": "#2f6ff0", "accent_hover": "#1d4fc2", "accent_text": "#1d4fc2",
        "accent_soft": "#eef3fe", "accent_soft_hover": "#dee8fd", "on_accent": "#ffffff",
        "contained": "#1c252e", "contained_hover": "#454f5b", "on_contained": "#ffffff",
        "disabled_bg": "#e5e8eb", "disabled_text": "#919eab",
        "danger": "#ff5630", "danger_hover": "#b71d18", "danger_soft": "#ffe4de",
        "success": "#118d57", "sidebar": "#ffffff", "nav_hover": "#f6f7f8", "drop": "#eef3fe",
        "drop_zone": "#f9fafb", "canvas": "#f4f6f8", "segment_on": "#ffffff", "tooltip": "#1c252e",
        "primary_tile": "#dee8fd", "primary_icon": "#1d4fc2", "info_tile": "#d6f4f9", "info_icon": "#006c9c",
        "warning_tile": "#fff2d6", "warning_icon": "#b76e00", "error_tile": "#ffe4de", "error_icon": "#b71d18",
        "success_tile": "#d6f1e8", "success_icon": "#007867",
        "secondary_tile": "#eddeff", "secondary_icon": "#5119b7",
    },
    "dark": {
        "bg": "#141a21", "surface": "#1c252e", "surface2": "#28323d", "border": "#2d343d",
        "field_border": "#414c56", "text": "#ffffff", "muted": "#919eab", "subtle": "#637381",
        "accent": "#2f6ff0", "accent_hover": "#7ea6ff", "accent_text": "#7ea6ff",
        "accent_soft": "#182842", "accent_soft_hover": "#1a2e53", "on_accent": "#ffffff",
        "contained": "#ffffff", "contained_hover": "#c4cdd5", "on_contained": "#1c252e",
        "disabled_bg": "#323a42", "disabled_text": "#637381",
        "danger": "#ff5630", "danger_hover": "#ffac82", "danger_soft": "#402d2e",
        "success": "#77ed8b", "sidebar": "#141a21", "nav_hover": "#1e252c", "drop": "#182842",
        "drop_zone": "#1a2129", "canvas": "#10151b", "segment_on": "#414c56", "tooltip": "#454f5b",
        "primary_tile": "#1f314d", "primary_icon": "#7ea6ff", "info_tile": "#183d49", "info_icon": "#61f3f3",
        "warning_tile": "#403a27", "warning_icon": "#ffd666", "error_tile": "#402d2e", "error_icon": "#ffac82",
        "success_tile": "#183a38", "success_icon": "#5be49b",
        "secondary_tile": "#2e274f", "secondary_icon": "#c684ff",
    },
}
TONES = ("primary", "info", "warning", "error", "secondary")

STYLESHEET = """
QWidget {{ color: {text}; font-size: 13px; }}
QMainWindow, #content {{ background: {bg}; }}
QToolTip {{
    background: {tooltip}; color: #ffffff; border: none; border-radius: 6px; padding: 4px 8px;
    font-size: 12px; font-weight: 500;
}}

/* ---- barre latérale */
#sidebar {{ background: {sidebar}; border-right: 1px solid {border}; }}
#sidebar QLabel#brand {{ font-size: 20px; font-weight: 800; }}
#sidebar QLabel#navHeader {{
    color: {subtle}; font-size: 11px; font-weight: 700; padding: 14px 12px 6px 12px;
}}
#sidebar QPushButton#creditLink {{
    border: none; background: transparent; padding: 4px 8px; font-size: 12px; color: {subtle}; text-align: left;
}}
#sidebar QPushButton#creditLink:hover {{ color: {accent_text}; }}
#aboutDialog QLabel#aboutHeader {{ color: {subtle}; font-size: 11px; font-weight: 700; padding-top: 4px; }}
#aboutDialog QFrame#aboutRule {{ border: none; background: {border}; max-height: 1px; }}
#navButton {{
    text-align: left; padding: 10px 12px; border: none; border-radius: 8px;
    background: transparent; font-size: 14px; font-weight: 500; color: {muted};
}}
#navButton:hover {{ background: {nav_hover}; color: {text}; }}
#navButton:checked {{ background: transparent; color: {accent_text}; font-weight: 600; }}
#navIndicator {{ background: {accent_soft}; border-radius: 8px; }}
#sidebarFooter {{ background: {surface2}; border-radius: 12px; }}
#sidebarFooter QLabel {{ background: transparent; }}
QLabel#statusPill {{ border-radius: 6px; padding: 3px 8px; font-size: 12px; font-weight: 700; }}
QLabel#statusPill[role="ok"] {{ background: {success_tile}; color: {success_icon}; }}
QLabel#statusPill[role="muted"] {{ background: {warning_tile}; color: {warning_icon}; }}
QPushButton#collapseButton {{
    background: {surface}; border: 1px solid {border}; border-radius: 13px; padding: 0;
    font-size: 14px; font-weight: 700; color: {muted};
}}
QPushButton#collapseButton:hover {{ color: {text}; background: {nav_hover}; }}

/* ---- textes */
QLabel[role="title"] {{ font-size: 24px; font-weight: 700; }}
QLabel[role="muted"] {{ color: {muted}; }}
QLabel[role="field"] {{ font-weight: 600; }}
QLabel[role="ok"] {{ color: {success}; }}
QLabel[role="error"] {{ color: {danger}; }}
QLabel#cardTitle {{ font-size: 15px; font-weight: 700; }}
QLabel#badge {{
    background: {error_tile}; color: {error_icon}; border: none; border-radius: 6px;
    font-size: 10px; font-weight: 800; padding: 3px 0;
}}
QLabel#iconTile {{ border-radius: 12px; }}
QLabel#iconTile[tone="primary"] {{ background: {primary_tile}; }}
QLabel#iconTile[tone="info"] {{ background: {info_tile}; }}
QLabel#iconTile[tone="warning"] {{ background: {warning_tile}; }}
QLabel#iconTile[tone="error"] {{ background: {error_tile}; }}
QLabel#iconTile[tone="secondary"] {{ background: {secondary_tile}; }}

/* ---- cartes et zones de dépôt */
#card {{ background: {surface}; border: 1px solid {border}; border-radius: 16px; }}
#toolCard {{ background: {surface}; border: 1px solid {border}; border-radius: 16px; }}
#toolCard:hover {{ border-color: {field_border}; }}
#toolCard:focus {{ border-color: {accent}; }}
#dropZone {{ background: {drop_zone}; border: 1px dashed {field_border}; border-radius: 16px; }}
#dropZone[dragging="true"] {{ background: {drop}; border-color: {accent}; }}
#fileRow {{ background: {surface}; border: 1px solid {border}; border-radius: 10px; }}

/* ---- boutons */
QPushButton {{
    background: transparent; border: 1px solid {field_border}; border-radius: 8px; padding: 6px 12px;
    font-weight: 600;
}}
QPushButton:hover {{ border-color: {text}; background: {nav_hover}; }}
QPushButton:disabled {{ color: {disabled_text}; border-color: {border}; background: transparent; }}
QPushButton[kind="primary"] {{
    background: {contained}; color: {on_contained}; border: none; font-weight: 700; padding: 8px 18px;
}}
QPushButton[kind="primary"]:hover {{ background: {contained_hover}; }}
QPushButton[kind="primary"]:disabled {{ background: {disabled_bg}; color: {disabled_text}; }}
QPushButton[kind="danger"] {{ color: {danger}; border-color: {danger_soft}; }}
QPushButton[kind="danger"]:hover {{ border-color: {danger}; background: {danger_soft}; }}
QPushButton[kind="danger"]:disabled {{ color: {disabled_text}; border-color: {border}; background: transparent; }}
QPushButton[kind="ghost"] {{ border: none; background: transparent; color: {subtle}; padding: 2px 6px; }}
QPushButton[kind="ghost"]:hover {{ color: {danger}; background: {danger_soft}; }}
QPushButton[kind="square"] {{ padding: 0; font-size: 15px; }}
QPushButton[kind="tool"] {{ padding: 0; border: none; background: transparent; border-radius: 8px; }}
QPushButton[kind="tool"]:hover {{ background: {nav_hover}; }}
QPushButton[kind="tool"]:checked {{ background: {accent_soft}; }}
QPushButton[kind="tool"]:checked:hover {{ background: {accent_soft_hover}; }}
QPushButton[kind="tool"]:disabled {{ background: transparent; }}
QFrame#separator {{ background: {border}; }}
QPushButton::menu-indicator {{ image: none; width: 0; }}
QPushButton[kind="icon"] {{ border: none; background: transparent; color: {muted}; padding: 2px 6px; }}
QPushButton[kind="icon"]:hover {{ color: {text}; background: {nav_hover}; }}

/* Contrôle segmenté : pastille grise et segment choisi dessinés par le widget (la pastille glisse). */
QPushButton[kind="segment"] {{
    border: none; border-radius: 7px; padding: 5px 14px; background: transparent; color: {muted};
}}
QPushButton[kind="segment"]:hover {{ color: {text}; background: transparent; }}
QPushButton[kind="segment"]:checked {{ background: transparent; color: {text}; font-weight: 700; }}

QMenu {{ background: {surface}; border: 1px solid {border}; border-radius: 10px; padding: 6px; }}
QMenu::item {{ padding: 7px 24px 7px 10px; border-radius: 6px; }}
QMenu::item:selected {{ background: {nav_hover}; color: {text}; }}
QMenu::item:disabled {{ color: {disabled_text}; }}
QMenu::separator {{ height: 1px; background: {border}; margin: 5px 4px; }}

/* ---- champs */
QComboBox, QLineEdit, QSpinBox, QDoubleSpinBox, QDateTimeEdit {{
    background: {surface}; border: 1px solid {field_border}; border-radius: 8px; padding: 6px 10px;
    min-height: 18px; selection-background-color: {accent_soft_hover}; selection-color: {text};
}}
QComboBox:hover, QLineEdit:hover, QSpinBox:hover, QDoubleSpinBox:hover {{ border-color: {subtle}; }}
QComboBox:focus, QLineEdit:focus, QSpinBox:focus, QDoubleSpinBox:focus {{ border-color: {text}; }}
QComboBox::drop-down {{ border: none; width: 28px; }}
QComboBox::down-arrow {{ image: url({assets}/chevron.svg); width: 12px; height: 12px; }}
QComboBox:disabled, QLineEdit:disabled, QSpinBox:disabled {{
    color: {disabled_text}; background: {surface2}; border-color: {border};
}}
QComboBox QAbstractItemView {{
    background: {surface}; border: 1px solid {border}; border-radius: 8px; padding: 4px;
    selection-background-color: {nav_hover}; selection-color: {text}; outline: none;
}}
QLineEdit[invalid="true"] {{ border-color: {danger}; }}

QCheckBox, QRadioButton {{ spacing: 8px; }}
QCheckBox::indicator, QRadioButton::indicator {{
    width: 16px; height: 16px; background: transparent; border: 2px solid {subtle};
}}
QCheckBox::indicator {{ border-radius: 5px; }}
QRadioButton::indicator {{ border-radius: 10px; }}
QCheckBox::indicator:hover, QRadioButton::indicator:hover {{ border-color: {accent}; background: {accent_soft}; }}
QCheckBox::indicator:checked {{ background: {accent}; border-color: {accent}; image: url({assets}/check.svg); }}
QRadioButton::indicator:checked {{ background: {surface}; border: 6px solid {accent}; width: 8px; height: 8px; }}
QCheckBox::indicator:disabled, QRadioButton::indicator:disabled {{ background: {surface2}; border-color: {border}; }}
QCheckBox:disabled, QRadioButton:disabled {{ color: {disabled_text}; }}

QProgressBar {{ background: {surface2}; border: none; border-radius: 3px; max-height: 6px; }}
QProgressBar::chunk {{ background: {accent}; border-radius: 3px; }}

QPlainTextEdit, QTextEdit, QListWidget {{
    background: {surface}; border: 1px solid {border}; border-radius: 12px; padding: 8px;
    selection-background-color: {accent_soft_hover}; selection-color: {text};
}}
QTextEdit#log {{ background: {surface2}; border: none; color: {muted}; padding: 10px 12px; }}
QListWidget#fileList {{ background: transparent; border: none; padding: 0; }}
QListWidget#thumbList {{ background: {surface2}; border: none; }}
QListWidget#recentList {{ background: transparent; border: none; padding: 0; }}
QListWidget#thumbList::item {{ color: {muted}; border-radius: 8px; }}
QListWidget#thumbList::item:selected {{ background: {accent_soft}; color: {accent_text}; }}
QListWidget#pageGrid::item {{ border-radius: 10px; padding: 4px; color: {muted}; }}
QListWidget#pageGrid::item:hover {{ background: {nav_hover}; }}
QListWidget#pageGrid::item:selected {{ background: {accent_soft}; color: {accent_text}; }}
QTextEdit#preview {{ border: none; background: transparent; }}
QTreeWidget {{ background: {surface}; border: 1px solid {border}; border-radius: 12px; padding: 6px; outline: none; }}
QTreeWidget::item {{ padding: 4px 2px; border-radius: 6px; }}
QTreeWidget::item:hover {{ background: {nav_hover}; }}
QTreeWidget::item:selected {{ background: {accent_soft}; color: {accent_text}; }}

/* ---- lecteur : barres flottantes */
#floatingBar {{ background: {surface}; border: 1px solid {border}; border-radius: 16px; }}
#floatingBar QLabel {{ background: transparent; }}
#floatingBar QComboBox, #floatingBar QLineEdit, #floatingBar QSpinBox {{
    background: {surface2}; border: 1px solid transparent; border-radius: 8px; padding: 4px 8px; min-height: 18px;
}}
#floatingBar QSpinBox {{ padding: 4px 2px; }}
#floatingBar QSpinBox::up-button, #floatingBar QSpinBox::down-button {{ subcontrol-origin: border; width: 0; height: 0; }}
#floatingBar QComboBox:hover, #floatingBar QSpinBox:hover {{ border-color: {field_border}; }}
#floatingBar QComboBox:focus, #floatingBar QLineEdit:focus, #floatingBar QSpinBox:focus {{ border-color: {text}; }}
#floatingBar QPushButton[kind="primary"] {{ padding: 6px 14px; border-radius: 8px; }}
#floatingBar QPushButton[kind="segment"] {{ padding: 4px 9px; }}
#sidePanel QPushButton[kind="segment"] {{ padding: 5px 8px; }}
#fieldEditor {{
    background: #ffffff; color: #000000; border: 2px solid {accent}; border-radius: 3px;
    selection-background-color: {accent_soft_hover}; selection-color: #000000;
}}
#textEditor {{
    background: transparent; border: 1px dashed {accent}; border-radius: 0; padding: 0;
    selection-background-color: {accent_soft_hover};
}}
#lineEditor {{
    background: #ffffff; border: 1px solid {accent}; border-radius: 2px; padding: 0; min-height: 0;
    selection-background-color: {accent_soft_hover};
}}
QLabel#toast {{
    background: {tooltip}; color: #ffffff; border-radius: 10px; padding: 9px 16px; font-weight: 600;
}}

/* ---- lecteur : onglets des documents, soulignés comme des onglets « Minimal » */
QTabBar#documentTabs {{ background: transparent; }}
QTabBar#documentTabs::tab {{
    background: transparent; border: none; border-bottom: 2px solid transparent;
    padding: 7px 6px; margin-right: 18px; color: {muted}; font-weight: 600;
}}
QTabBar#documentTabs::tab:hover {{ color: {text}; }}
QTabBar#documentTabs::tab:selected {{ color: {text}; border-bottom-color: {text}; }}
QTabBar#documentTabs QToolButton {{ background: {surface}; border: 1px solid {border}; border-radius: 6px; }}
QPushButton#tabClose {{ border: none; background: transparent; border-radius: 5px; padding: 0; }}
QPushButton#tabClose:hover {{ background: {nav_hover}; }}

QScrollBar:vertical {{ background: transparent; width: 10px; margin: 2px; }}
QScrollBar:horizontal {{ background: transparent; height: 10px; margin: 2px; }}
QScrollBar::handle:vertical {{ background: {field_border}; border-radius: 3px; min-height: 28px; margin: 0 1px; }}
QScrollBar::handle:horizontal {{ background: {field_border}; border-radius: 3px; min-width: 28px; margin: 1px 0; }}
QScrollBar::handle:hover {{ background: {subtle}; }}
QScrollBar::add-line, QScrollBar::sub-line {{ height: 0; width: 0; }}
QScrollBar::add-page, QScrollBar::sub-page {{ background: transparent; }}
QSplitter::handle {{ background: transparent; }}
QSlider::groove:horizontal {{ height: 6px; background: {surface2}; border-radius: 3px; }}
QSlider::sub-page:horizontal {{ background: {accent}; border-radius: 3px; }}
QSlider::handle:horizontal {{
    width: 16px; height: 16px; margin: -6px 0; border-radius: 9px; background: #ffffff; border: 1px solid {field_border};
}}
QSlider::handle:horizontal:hover {{ border-color: {accent}; }}
"""


class Theme(QObject):
    """Applique la palette et la feuille de style ; suit le thème du système en mode « system »."""

    changed = Signal()

    def __init__(self, app: QApplication) -> None:
        super().__init__(app)
        self._app = app
        self.mode = "system"
        app.setStyle("Fusion")
        app.styleHints().colorSchemeChanged.connect(lambda _: self._apply())
        self._apply()

    @property
    def scheme(self) -> str:
        if self.mode in ("light", "dark"):  # certaines plateformes ignorent setColorScheme
            return self.mode
        return "dark" if self._app.styleHints().colorScheme() == Qt.ColorScheme.Dark else "light"

    def color(self, token: str) -> str:
        return TOKENS[self.scheme][token]

    def set_mode(self, mode: str) -> None:
        if mode == self.mode:
            return  # réappliquer la feuille de style repolirait toute l'interface pour rien
        self.mode = mode
        self._app.styleHints().setColorScheme(
            {"light": Qt.ColorScheme.Light, "dark": Qt.ColorScheme.Dark}.get(mode, Qt.ColorScheme.Unknown)
        )
        self._apply()

    def _apply(self) -> None:
        t = TOKENS[self.scheme]
        palette = QPalette()
        for role, token in [
            (QPalette.Window, "bg"), (QPalette.Base, "surface"), (QPalette.AlternateBase, "surface2"),
            (QPalette.Button, "surface"), (QPalette.Text, "text"), (QPalette.WindowText, "text"),
            (QPalette.ButtonText, "text"), (QPalette.PlaceholderText, "muted"), (QPalette.Highlight, "accent"),
            (QPalette.HighlightedText, "on_accent"), (QPalette.ToolTipBase, "surface"), (QPalette.ToolTipText, "text"),
        ]:
            palette.setColor(role, QColor(t[token]))
        palette.setColor(QPalette.Link, QColor(t["accent_text"]))
        palette.setColor(QPalette.LinkVisited, QColor(t["accent_text"]))
        palette.setColor(QPalette.Disabled, QPalette.Text, QColor(t["muted"]))
        palette.setColor(QPalette.Disabled, QPalette.ButtonText, QColor(t["muted"]))
        self._app.setPalette(palette)
        self._app.setStyleSheet(STYLESHEET.format(assets=ASSETS, **t))
        self.changed.emit()


_theme: Theme | None = None


def install(app: QApplication) -> Theme:
    """Installe le thème une seule fois : le réappliquer repolirait toutes les fenêtres existantes."""
    global _theme
    if _theme is None or _theme.parent() is not app:
        _theme = Theme(app)
    return _theme


def current() -> Theme:
    assert _theme is not None, "theme.install() doit être appelé au démarrage"
    return _theme


def repolish(widget) -> None:
    """À appeler après avoir changé une propriété dynamique utilisée par la feuille de style."""
    widget.style().unpolish(widget)
    widget.style().polish(widget)


class Shadow(QGraphicsDropShadowEffect):
    """Ombre douce sous une carte, à la manière des cartes « Minimal » ; suit le thème.

    En sombre, l'ombre se voit à peine : c'est la teinte plus claire de la carte qui la détache.
    Méthode liée d'un QObject : Qt la déconnecte d'elle-même à la destruction de l'ombre.
    """

    def __init__(self, widget: QWidget, blur: float, dy: float, strength: float = 1.0) -> None:
        super().__init__(widget)
        self.setBlurRadius(blur)
        self.setOffset(0, dy)
        self.strength = strength
        self.amount = 0.0  # soulèvement au survol, de 0 à 1
        current().changed.connect(self.repaint_color)
        self.repaint_color()

    def repaint_color(self) -> None:
        alpha = 90 if current().scheme == "dark" else 56
        color = QColor(0, 0, 0) if current().scheme == "dark" else QColor(145, 158, 171)
        color.setAlpha(min(255, round(alpha * self.strength)))
        self.setColor(color)

    def lift(self, amount: float) -> None:
        """Survol : l'ombre s'étire et fonce, la carte semble se soulever."""
        self.amount = amount
        self.setBlurRadius(32 + 16 * amount)
        self.setOffset(0, 8 + 6 * amount)
        self.strength = 1.0 + 0.8 * amount
        self.repaint_color()


def elevate(widget: QWidget, blur: float = 32, dy: float = 8) -> Shadow:
    shadow = Shadow(widget, blur, dy)
    widget.setGraphicsEffect(shadow)
    return shadow
