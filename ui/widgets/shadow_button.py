from PySide6.QtWidgets import QPushButton, QGraphicsDropShadowEffect
from PySide6.QtGui import QColor


class ShadowButton(QPushButton):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        effect = QGraphicsDropShadowEffect()
        effect.setOffset(1, 1)
        effect.setBlurRadius(5)
        effect.setColor(QColor(255, 255, 255))
        self.setGraphicsEffect(effect)
