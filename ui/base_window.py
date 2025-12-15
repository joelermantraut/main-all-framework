from PySide6.QtWidgets import QWidget
from PySide6.QtGui import QIcon


class BaseWindow(QWidget):
    def __init__(self, icon_path: str | None = None) -> None:
        super().__init__()
        if icon_path:
            self.setWindowIcon(QIcon(icon_path))

    def __repr__(self) -> str:
        return self.__class__.__name__
