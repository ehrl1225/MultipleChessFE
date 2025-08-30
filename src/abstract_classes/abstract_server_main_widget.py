from PyQt6.QtWidgets import QWidget

from src.abstract_classes.abstract_server_worker import AbstractServerWorker
from src.server.server import Server

class AbstractServerMainWidget(QWidget):

    server:Server
    server_worker:AbstractServerWorker

    def __init__(self):
        super().__init__()