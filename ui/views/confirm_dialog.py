from PySide6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout
from PySide6.QtCore import Qt, QTimer, Signal, QThread

from ui.builder import WidgetBuilder

class ConfirmDialog(QDialog):
    def __init__(
        self,
        title: str,
        text: str,
        parent=None,
        confirm_text: str = "OK",
        cancel_text: str | None = "Cancel",
        timeout_ms: int | None = None,
    ):
        super().__init__(parent)

        self.setObjectName("notification")
        self.setWindowTitle(title)
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint)

        builder = WidgetBuilder()

        layout = QVBoxLayout(self)

        label = builder.label(text, 11, Qt.AlignCenter)
        label.setObjectName("notification_text")
        layout.addWidget(label)

        buttons_layout = QHBoxLayout()
        layout.addLayout(buttons_layout)

        btn_ok = builder.button(confirm_text, 11, object_name="confirm")
        btn_ok.clicked.connect(self.accept)
        buttons_layout.addWidget(btn_ok)

        if cancel_text:
            btn_cancel = builder.button(cancel_text, 11, object_name="cancel")
            btn_cancel.clicked.connect(self.reject)
            buttons_layout.addWidget(btn_cancel)

        if timeout_ms is not None:
            QTimer.singleShot(timeout_ms, self._auto_close)

    def _auto_close(self) -> None:
        if self.isVisible():
            self.accept()
