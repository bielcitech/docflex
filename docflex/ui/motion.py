"""Animations de l'interface : durées communes, et respect du réglage « Réduire les animations ».

Quand les animations sont coupées (réglage du système, ou `DOCFLEX_REDUCE_MOTION=1` pour les
tests), chaque animation arrive directement à sa fin, dans le même appel : le code appelant
n'a pas à distinguer les deux cas.
"""

from __future__ import annotations

import os
import subprocess
import sys
from typing import Callable

from PySide6.QtCore import QEasingCurve, QObject, Qt, QVariantAnimation
from PySide6.QtWidgets import QGraphicsOpacityEffect, QLabel, QWidget

SCROLL_MS = 260    # défilement vers une page, un signet, un résultat
FADE_MS = 180      # fondu entre deux vues
PILL_MS = 200      # pastille d'un contrôle segmenté ou du menu
ZOOM_MS = 200      # zoom par les boutons et le menu

_enabled: bool | None = None


def _system_reduces_motion() -> bool:
    if os.environ.get("DOCFLEX_REDUCE_MOTION") == "1":
        return True
    try:
        if sys.platform == "darwin":
            out = subprocess.run(["defaults", "read", "com.apple.universalaccess", "reduceMotion"],
                                 capture_output=True, text=True, timeout=2)
            return out.stdout.strip() == "1"
        if sys.platform == "win32":
            import ctypes  # SPI_GETCLIENTAREAANIMATION : animations de Windows désactivées ?

            value = ctypes.c_bool(True)
            ctypes.windll.user32.SystemParametersInfoW(0x1042, 0, ctypes.byref(value), 0)
            return not value.value
    except Exception:
        pass
    return False


def enabled() -> bool:
    global _enabled
    if _enabled is None:
        _enabled = not _system_reduces_motion()
    return _enabled


def set_enabled(value: bool | None) -> None:
    """Force les animations (tests) ; None : revenir au réglage du système."""
    global _enabled
    _enabled = value


def tween(owner: QObject, ms: int, start: float, end: float, on_value: Callable[[float], None],
          on_done: Callable[[], None] | None = None,
          curve: QEasingCurve.Type = QEasingCurve.OutCubic) -> QVariantAnimation | None:
    """Fait varier une valeur de `start` à `end` ; sans animation, applique `end` tout de suite.

    Retourne l'animation lancée (à garder pour pouvoir l'arrêter), ou None."""
    if not enabled() or ms <= 0 or start == end:
        on_value(end)
        if on_done:
            on_done()
        return None
    anim = QVariantAnimation(owner)
    anim.setDuration(ms)
    anim.setEasingCurve(curve)
    anim.setStartValue(float(start))
    anim.setEndValue(float(end))
    anim.valueChanged.connect(lambda value: on_value(float(value)))
    if on_done:
        anim.finished.connect(on_done)
    anim.finished.connect(anim.deleteLater)
    anim.start()
    return anim


def crossfade(area: QWidget, switch: Callable[[], None]) -> None:
    """Change le contenu de `area` (`switch()`) en fondu enchaîné.

    L'ancien contenu, figé en image, s'efface par-dessus le nouveau, déjà en place et cliquable.
    Aucun effet n'est posé sur les pages elles-mêmes : leurs ombres et fondus restent intacts
    (Qt gère mal les effets graphiques imbriqués).
    """
    if not enabled() or not area.isVisible() or area.width() <= 0:
        switch()
        return
    snapshot = area.grab()
    switch()
    veil = QLabel(area)
    veil.setAttribute(Qt.WA_TransparentForMouseEvents)
    veil.setPixmap(snapshot)
    veil.setGeometry(area.rect())
    opacity = QGraphicsOpacityEffect(veil)
    veil.setGraphicsEffect(opacity)
    veil.show()
    veil.raise_()
    tween(veil, FADE_MS, 1.0, 0.0, opacity.setOpacity, veil.deleteLater, QEasingCurve.InOutQuad)
