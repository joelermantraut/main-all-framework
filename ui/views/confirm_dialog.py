from PySide6.QtWidgets import QHBoxLayout
from PySide6.QtCore import Qt, QTimer

from ui.views.dialog_base import DialogBase
from ui.builder import WidgetBuilder

class ConfirmDialog(DialogBase):
    def __init__(
        self,
        title: str,
        text: str,
        parent=None,
        confirm_text: str = "OK",
        cancel_text: str | None = "Cancel",
        timeout_ms: int | None = None,
    ) -> None:
        super().__init__(
            title=title,
            parent=parent,
            modal=True,
            frameless=True,
            object_name="notification",
        )

        builder = WidgetBuilder()

        label = builder.label(text, 11, Qt.AlignCenter)
        label.setObjectName("notification_text")
        self.layout.addWidget(label)

        buttons_layout = QHBoxLayout()
        self.layout.addLayout(buttons_layout)

        btn_ok = builder.button(confirm_text, 11)
        btn_ok.setObjectName("confirm")
        btn_ok.clicked.connect(self.accept)
        buttons_layout.addWidget(btn_ok)

        if cancel_text:
            btn_cancel = builder.button(cancel_text, 11)
            btn_cancel.setObjectName("cancel")
            btn_cancel.clicked.connect(self.reject)
            buttons_layout.addWidget(btn_cancel)

        if timeout_ms is not None:
            QTimer.singleShot(timeout_ms, self._auto_close)

    def _auto_close(self) -> None:
        if self.isVisible():
            self.accept()
