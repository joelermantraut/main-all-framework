from PySide6.QtWidgets import QDialog, QVBoxLayout
from PySide6.QtCore import Qt


class DialogBase(QDialog):
    def __init__(
        self,
        title: str,
        parent=None,
        modal: bool = True,
        frameless: bool = True,
        object_name: str = "notification",
    ) -> None:
        super().__init__(parent)

        self.setWindowTitle(title)
        self.setModal(modal)

        flags = Qt.Dialog
        if frameless:
            flags |= Qt.FramelessWindowHint
        self.setWindowFlags(flags)

        self.setObjectName(object_name)

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(12, 12, 12, 12)
        self.layout.setSpacing(8)
