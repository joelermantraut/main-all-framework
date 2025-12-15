from PySide6.QtWidgets import QVBoxLayout, QApplication
from PySide6.QtCore import Qt

from ui.base_window import BaseWindow
from ui.builder import WidgetBuilder
from ui.styles.loader import load_stylesheet

from ui.views.confirm_dialog import ConfirmDialog

import sys


class ExampleWindow(BaseWindow):
    def __init__(self) -> None:
        super().__init__(icon_path="images/logo.ico")

        builder = WidgetBuilder()
        layout = QVBoxLayout(self)

        layout.addWidget(builder.label("Title", 16, Qt.AlignCenter))
        layout.addWidget(builder.line_edit("Paste here", 11))
        layout.addWidget(builder.checkbox("Enable option", 11))
        layout.addWidget(
            builder.button(
                "Submit",
                11,
                object_name="primary",
                callback=self.on_button_clicked
            )
        )

    def on_button_clicked(self):
        dlg = ConfirmDialog(
            title="Confirm",
            text="Are you sure?",
            timeout_ms=3000,
        )
        dlg.exec()


def main() -> None:
    app = QApplication(sys.argv)

    stylesheet = load_stylesheet(
        "ui/styles/theme.qss.template",
        "ui/styles/palettes/dark.json",
    )
    app.setStyleSheet(stylesheet)

    window = ExampleWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()