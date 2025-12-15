from PySide6.QtWidgets import QProgressBar
from PySide6.QtCore import Qt, Signal, QThread

from ui.views.dialog_base import DialogBase
from ui.builder import WidgetBuilder

class ProgressDialog(DialogBase):

    class _Worker(QThread):
        value_emitted = Signal(object)
        progress_emitted = Signal(int)
        finished = Signal()

        def __init__(self, generator_func):
            super().__init__()
            self.generator_func = generator_func
            self._running = True

        def run(self):
            try:
                for item in self.generator_func():
                    if not self._running:
                        break

                    if isinstance(item, tuple):
                        value, progress = item
                        self.value_emitted.emit(value)
                        self.progress_emitted.emit(progress)
                    else:
                        self.value_emitted.emit(item)
            finally:
                self.finished.emit()

        def stop(self):
            self._running = False

    def __init__(
        self,
        start_text: str,
        title: str,
        prefix: str = "",
        callback=None,
        parent=None,
        show_progress: bool = True,
    ):
        super().__init__(
            title=title,
            parent=parent,
            modal=False,
        )

        self.prefix = prefix
        self.callback = callback

        builder = WidgetBuilder()

        self.label = builder.label(start_text, 11, Qt.AlignCenter)
        self.label.setObjectName("progress_label")
        self.layout.addWidget(self.label)

        self.progress_bar = None
        if show_progress:
            self.progress_bar = QProgressBar()
            self.progress_bar.setRange(0, 100)
            self.progress_bar.setValue(0)
            self.layout.addWidget(self.progress_bar)

    def start(self, generator_func):
        self.show()

        self.worker = self._Worker(generator_func)
        self.worker.value_emitted.connect(self._update_label)
        self.worker.progress_emitted.connect(self._update_progress)
        self.worker.finished.connect(self._finish)
        self.worker.start()

    def _update_label(self, value):
        self.label.setText(f"{self.prefix}{value}")

    def _update_progress(self, value: int):
        if self.progress_bar:
            self.progress_bar.setValue(value)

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
