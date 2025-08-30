from PyQt6.QtWidgets import QWidget


class AbstractClientConnectWidget(QWidget):
    def __init__(self):
        super().__init__()

    def connect2(self):
        raise NotImplementedError
