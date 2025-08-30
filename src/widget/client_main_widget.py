from PyQt6.QtWidgets import QWidget

from src.client.client_worker import ClientWorker
from src.widget.client_chess_widget import ClientChessWidget
from src.widget.client_connect_widget import ClientConnectWidget
from src.abstract_classes.abstract_client_main_widget import AbstractClientMainWidget
from functools import partial


class ClientMainWidget(AbstractClientMainWidget):

    def __init__(self, client):
        super().__init__()
        self.client = client
        self.worker = ClientWorker(self)
        self.initUI()

    def initUI(self):
        self.chess_widget = ClientChessWidget(self)
        self.connect_widget = ClientConnectWidget(self)
        self.connect_widget.show()
        self.setUI()

    def setUI(self):
        self.worker.start()
        self.chess_widget.closed.connect(partial(self.changeWidget, "connect"))

    def hide_all(self):
        self.chess_widget.hide()
        self.connect_widget.hide()

    def changeWidget(self, name:str):
        self.hide_all()
        if (name == "connect"):
            self.connect_widget.show()
        elif (name == "chess"):
            self.chess_widget.show()

    def closeEvent(self, event):
        self.worker.stop()
        event.accept()