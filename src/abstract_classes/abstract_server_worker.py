from PyQt6.QtCore import QThread, pyqtSignal

class AbstractServerWorker(QThread):
    readChat:pyqtSignal
    readMsg:pyqtSignal
    voted:pyqtSignal
    connected : pyqtSignal()
    disconnected = pyqtSignal()

    def __init__(self):
        super().__init__()