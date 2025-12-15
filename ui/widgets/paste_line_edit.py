from PySide6.QtWidgets import QLineEdit, QApplication


class PasteLineEdit(QLineEdit):
    def contextMenuEvent(self, event) -> None:
        text = QApplication.clipboard().text()
        self.setText(text)
        event.accept()
