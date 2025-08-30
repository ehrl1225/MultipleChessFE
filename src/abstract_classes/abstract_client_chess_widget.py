from PyQt6.QtCore import pyqtSignal
from PyQt6.QtWidgets import QWidget
from src.client.client import Client
from src.abstract_classes.abstract_client_worker import AbstractClientWorker
from src.widget.chess_board_widget import ChessBoardWidget

class AbstractClientChessWidget(QWidget):
    worker: AbstractClientWorker
    client: Client
    closed: pyqtSignal
    chess_board :ChessBoardWidget

    def __init__(self):
        super().__init__()

    def setChessColor(self):
        raise NotImplemented
