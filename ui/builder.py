from PySide6.QtWidgets import (
    QPushButton,
    QLabel,
    QRadioButton,
    QCheckBox,
    QComboBox,
)
from PySide6.QtGui import QFont, QIcon
from PySide6.QtCore import Qt
from typing import Callable, Optional

from .widgets.paste_line_edit import PasteLineEdit
from .widgets.shadow_button import ShadowButton


class WidgetBuilder:
    def _font(self, size: int) -> QFont:
        font = QFont()
        font.setPointSize(size)
        return font

    def button(
        self,
        text: str,
        font_size: int,
        callback: Optional[Callable] = None,
        icon_path: Optional[str] = None,
        tooltip: Optional[str] = None,
        object_name: Optional[str] = None,
    ) -> QPushButton:
        btn = ShadowButton(text)
        btn.setFont(self._font(font_size))

        if icon_path:
            btn.setIcon(QIcon(icon_path))
        if tooltip:
            btn.setToolTip(tooltip)
        if object_name:
            btn.setObjectName(object_name)
        if callback:
            btn.clicked.connect(callback)

        return btn

    def label(
        self,
        text: str,
        font_size: int,
        alignment: Qt.AlignmentFlag = Qt.AlignLeft,
    ) -> QLabel:
        lbl = QLabel(text)
        lbl.setFont(self._font(font_size))
        lbl.setAlignment(alignment | Qt.AlignVCenter)
        return lbl

    def line_edit(
        self,
        placeholder: str,
        font_size: int,
    ) -> PasteLineEdit:
        le = PasteLineEdit()
        le.setPlaceholderText(placeholder)
        le.setFont(self._font(font_size))
        return le

    def radio_button(
        self,
        text: str,
        font_size: int,
        callback: Optional[Callable] = None,
    ) -> QRadioButton:
        rb = QRadioButton(text)
        rb.setFont(self._font(font_size))
        if callback:
            rb.toggled.connect(callback)
        return rb

    def checkbox(
        self,
        text: str,
        font_size: int,
        callback: Optional[Callable] = None,
    ) -> QCheckBox:
        cb = QCheckBox(text)
        cb.setFont(self._font(font_size))
        if callback:
            cb.stateChanged.connect(callback)
        return cb

    def combobox(
        self,
        items: list[str],
        font_size: int,
        callback: Optional[Callable] = None,
    ) -> QComboBox:
        combo = QComboBox()
        combo.addItems(items)
        combo.setFont(self._font(font_size))
        if callback:
            combo.currentIndexChanged.connect(callback)
        return combo
