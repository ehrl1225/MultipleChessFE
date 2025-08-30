from PyQt6.QtWidgets import QWidget, QTextBrowser, QPushButton, QLineEdit, QHBoxLayout, QVBoxLayout, QGroupBox, QLabel, \
    QApplication

from src.chess.chess_color import ChessColor
from src.server.server import Server
from src.server.server_worker import ServerWorker
from src.widget.server_test_widget import ServerTestWidget
from src.abstract_classes.abstract_server_main_widget import AbstractServerMainWidget
from src.widget.server_client_manager_widget import ServerClientManagerWidget

class ClientWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.text = QLabel("", self)

        vbox = QVBoxLayout()
        vbox.addWidget(self.text)
        self.setLayout(vbox)


class ServerMainWidget(AbstractServerMainWidget):
    def __init__(self, server):
        super().__init__()
        self.server:Server = server
        self.initUI()

    def initUI(self):
        self.tb = QTextBrowser(self)
        self.start_btn = QPushButton('Start', self)
        self.stop_btn = QPushButton('Stop', self)
        self.le = QLineEdit(self)
        self.send_btn = QPushButton('Send', self)
        self.clients = QGroupBox('Clients', self)
        self.server_worker = ServerWorker(self.server)
        self.test_wg = ServerTestWidget(self)
        self.client_manager = ServerClientManagerWidget(self.server)
        self.teamCount = QLabel("white:0, black:0, viewer:0")

        self.setUI()

        self.btnHbox = QHBoxLayout()
        self.btnHbox.addWidget(self.start_btn)

        text_hbox = QHBoxLayout()
        text_hbox.addWidget(self.le)
        text_hbox.addWidget(self.send_btn)

        vbox = QVBoxLayout()
        vbox.addLayout(self.btnHbox)
        vbox.addWidget(self.tb)
        vbox.addLayout(text_hbox)

        vbox2 = QVBoxLayout()
        vbox2.addWidget(self.client_manager)

        vbox3 = QVBoxLayout()
        vbox3.addWidget(self.client_manager)
        vbox3.addWidget(self.teamCount)

        main_hbox = QHBoxLayout()
        main_hbox.addLayout(vbox)
        main_hbox.addLayout(vbox3)

        self.resize(1000, 400)
        self.move(0, 400)

        self.setLayout(main_hbox)
        self.show()
        self.test_wg.show()
        self.client_manager.show()

    def setUI(self):
        self.clients.hide()
        self.stop_btn.hide()
        self.start_btn.pressed.connect(self.startServer)
        self.stop_btn.pressed.connect(self.stopServer)
        self.le.returnPressed.connect(self.sendChat)
        self.send_btn.pressed.connect(self.sendChat)
        self.server_worker.start()
        self.server_worker.connected.connect(self.setClients)
        self.server_worker.disconnected.connect(self.setClients)
        self.server_worker.readChat.connect(self.addChat)

    def startServer(self):
        self.btnHbox.removeWidget(self.start_btn)
        self.btnHbox.addWidget(self.stop_btn)
        self.start_btn.hide()
        self.stop_btn.show()
        self.server.startServer()

    def stopServer(self):
        self.btnHbox.removeWidget(self.stop_btn)
        self.btnHbox.addWidget(self.start_btn)
        self.stop_btn.hide()
        self.start_btn.show()
        self.server.stopServer()
        self.server.initServer()

    def sendChat(self):
        text = self.le.text()
        self.le.clear()
        self.server.sendChat(text)

    def closeEvent(self, event):
        QApplication.closeAllWindows()
        event.accept()

    def addChat(self, chat):
        self.tb.append(chat)

    def setClients(self):
        self.client_manager.setTable()
        whiteTeamCount = 0
        blackTeamCount = 0
        viewerCount = 0
        for client in self.server.clients:
            if client.color == ChessColor.White:
                whiteTeamCount += 1
            elif client.color == ChessColor.Black:
                blackTeamCount += 1
            elif client.color == ChessColor.NonColor:
                viewerCount += 1
        self.teamCount.setText(f"white:{whiteTeamCount}, black:{blackTeamCount}, viewer:{viewerCount}")
