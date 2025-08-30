from PyQt6.QtCore import QThread, pyqtSignal

from src.chess.chess_class import ChessClass
from src.chess.chess_promote_vote import ChessPromoteVote
from src.util.common import MyMessage
from src.server.server import Server
from src.util.ClientData import ClientData
from src.abstract_classes.abstract_server_worker import AbstractServerWorker


class ServerWorker(AbstractServerWorker):
    readChat = pyqtSignal(str)
    readMsg = pyqtSignal(MyMessage)
    voted = pyqtSignal(int)
    connected = pyqtSignal()
    disconnected = pyqtSignal()

    def __init__(self, server:Server):
        super().__init__()
        self.server = server

    def run(self):


        while True:
            if self.server.getChatCount()>0:
                chat = self.server.readChat()
                self.readChat.emit(chat)
            if self.server.getMessageCount()>0:
                msg = self.server.readMessage()
                if msg.getNode() == 'r':
                    pass
                elif msg.getNode() == 'n':
                    client_sock = msg.getClientSock()
                    nickname = msg.getNickname()
                    self.server.setClientNickname(client_sock, nickname)
                    # print(f"python : {client_sock} : {nickname}")
                elif msg.getNode() == 'o':
                    client_sock = msg.getClientSock()
                    color = msg.getColor()
                    self.server.setClientColor(client_sock, color)
                    # print(f"python : {client_sock} : {color}")
                    self.connected.emit()
                elif msg.getNode() == 'v':
                    vote_count = self.server.getVoteCount()
                    self.voted.emit(vote_count)
                elif msg.getNode() == 'V':
                    vote_count = self.server.getVoteCount()
                    self.voted.emit(vote_count)
                elif msg.getNode() == 'Q':
                    self.server.removeClient(msg.getClientSock())
                    self.disconnected.emit()

                elif msg.getNode() == 'W':
                    self.server.ldvoteWork()

                elif msg.getNode() == 'L':
                    self.server.ldvoteWork()

                elif msg.getNode() == 'T':
                    chessClass = ChessClass.getByNum(msg.getChessPieceId())
                    promoteVote = ChessPromoteVote()
                    promoteVote.chessClass = chessClass
                    promoteVote.clientData = msg.getClientSock()
                    self.server.addPromoteVote(promoteVote)