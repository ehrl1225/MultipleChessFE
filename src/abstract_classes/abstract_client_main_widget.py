from src.abstract_classes.abstract_client_chess_widget import AbstractClientChessWidget
from src.abstract_classes.abstract_client_connect_widget import AbstractClientConnectWidget
from src.client.client import Client
from PyQt6.QtWidgets import QWidget

from src.abstract_classes.abstract_client_worker import AbstractClientWorker

class AbstractClientMainWidget(QWidget):
    client: Client
    worker: AbstractClientWorker
    chess_widget: AbstractClientChessWidget
    connect_widget: AbstractClientConnectWidget

    def __init__(self):
        super().__init__()


    def hide_all(self):
        raise NotImplemented

    def changeWidget(self, name:str):
        raise NotImplemented
