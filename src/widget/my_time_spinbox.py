from PyQt6.QtWidgets import QSpinBox


class MyTimeSpinBox(QSpinBox):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setRange(1, 10000)
        self.setValue(60)

    def textFromValue(self, v):
        minute = v // 60
        second = v % 60
        return f"{minute}분 {second:02d}초"
