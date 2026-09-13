from ui.views.confirm_dialog import ConfirmDialog
from PySide6.QtWidgets import QPushButton, QDialog
from PySide6.QtCore import Qt

class TestConfirmDialog():

    def test_confirm_dialog_creation(self, qtbot):
        dlg = ConfirmDialog(
            title="Test",
            text="Hello",
        )

        qtbot.addWidget(dlg)

        assert dlg.objectName() == "notification"
        assert dlg.windowFlags() & Qt.Dialog
        assert dlg.windowFlags() & Qt.FramelessWindowHint
        assert dlg.isModal()

    def test_confirm_dialog_cancel(self, qtbot):
        dlg = ConfirmDialog(
            title="Test",
            text="Cancel?",
            cancel_text="Cancel",
        )

        qtbot.addWidget(dlg)
        dlg.show()

        cancel_btn = dlg.findChild(QPushButton, "cancel")
        assert cancel_btn is not None

        qtbot.mouseClick(cancel_btn, Qt.LeftButton)

        qtbot.waitUntil(lambda: not dlg.isVisible(), timeout=1000)

        assert dlg.result() == QDialog.Rejected