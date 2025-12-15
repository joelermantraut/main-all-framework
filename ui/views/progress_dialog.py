from PySide6.QtWidgets import QDialog, QVBoxLayout
from PySide6.QtCore import Qt, Signal, QThread

from ui.builder import WidgetBuilder

class ProgressDialog(QDialog):

    class _Worker(QThread):
        value_emitted = Signal(object)
        finished = Signal()

        def __init__(self, generator_func):
            super().__init__()
            self.generator_func = generator_func
            self._running = True

        def run(self):
            try:
                for value in self.generator_func():
                    if not self._running:
                        break
                    self.value_emitted.emit(value)
            finally:
                self.finished.emit()

        def stop(self):
            self._running = False

    def __init__(
        self,
        start_text: str,
        title: str,
        prefix: str,
        callback=None,
        parent=None,
    ):
        super().__init__(parent)

        self.setObjectName("notification")
        self.setWindowTitle(title)
        self.setWindowFlags(Qt.Dialog | Qt.FramelessWindowHint)
        self.setModal(False)

        self.prefix = prefix
        self.callback = callback

        builder = WidgetBuilder()

        layout = QVBoxLayout(self)

        self.label = builder.label(start_text, 11, Qt.AlignCenter)
        self.label.setObjectName("progress_label")
        layout.addWidget(self.label)

    def start(self, generator_func):
        self.show()

        self.worker = self._Worker(generator_func)
        self.worker.value_emitted.connect(self._update_label)
        self.worker.finished.connect(self._finish)
        self.worker.start()

    def _update_label(self, value):
        self.label.setText(f"{self.prefix}{value}")

    def _finish(self):
        self.worker.quit()
        self.worker.wait()
        self.close()

        if self.callback:
            self.callback()

    def closeEvent(self, event):
        if hasattr(self, "worker") and self.worker.isRunning():
            self.worker.stop()
            self.worker.quit()
            self.worker.wait()
        super().closeEvent(event)
