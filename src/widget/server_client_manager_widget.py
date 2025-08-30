from PyQt6.QtWidgets import QTableWidget, QPushButton, QTableWidgetItem

from src.chess.chess_color import ChessColor
from src.server.server import Server
from functools import partial
from src.util.ClientData import ClientData

header = ["client_socket", "client_nickname","color" ,"btn"]

class ServerClientManagerWidget(QTableWidget):
    def __init__(self, server:Server):
        super().__init__()
        self.server = server
        self.initUI()

    def initUI(self):
        # self.initTable()
        self.setUI()

    def setUI(self):
        self.setColumnCount(4)
        self.setRowCount(self.server.getClientCount())
        self.setHorizontalHeaderLabels(header)

    def initTable(self):
        for i in range(self.rowCount()):
            for j in range(4):
                item = QTableWidgetItem()
                self.setItem(i, j, item)
            btn = QPushButton("X")
            btn.pressed.connect(partial(self.kickClient, i))
            self.setCellWidget(i, 3, btn)

    def kickClient(self, index:int):
        data = self.server.clients
        client_sock = data[index].client_socket
        self.server.closeClient(client_sock)

    def setTable(self):
        data = self.server.clients
        self.setRowCount(len(data))
        for i in range(self.rowCount()):
            client_data = data[i]
            client_socket = QTableWidgetItem()
            client_nickname = QTableWidgetItem()
            color = QTableWidgetItem()
            btn = QPushButton("X")

            client_socket.setText(str(client_data.client_socket))
            client_nickname.setText(str(client_data.client_nickname))
            color.setText(str(client_data.color))
            btn.pressed.connect(partial(self.kickClient, i))

            self.setItem(i, 0, client_socket)
            self.setItem(i, 1, client_nickname)
            self.setItem(i, 2, color)
            self.setCellWidget(i, 3, btn)


    def addClient(self,client:ClientData):
        data = self.server.clients
        self.setRowCount(len(data))
        for d in data:
            if d.client_socket == client.client_socket:
                d.client_nickname = client.client_nickname
                d.color = client.color
                break
        else:
            data.append(client)
