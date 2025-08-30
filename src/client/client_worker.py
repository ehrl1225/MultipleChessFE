from PyQt6.QtCore import pyqtSignal
from src.abstract_classes.abstract_client_main_widget import AbstractClientMainWidget
from src.abstract_classes.abstract_client_worker import AbstractClientWorker
from src.chess.chess_class import ChessClass
from src.chess.chess_vote_result import ChessVoteResult
from src.util.common import MoveData

class ClientWorker(AbstractClientWorker):
    readChat = pyqtSignal(str)
    connect = pyqtSignal()
    vote_done = pyqtSignal()
    vote_piece = pyqtSignal()
    vote_location = pyqtSignal()
    update_piece = pyqtSignal(MoveData)
    win = pyqtSignal()
    draw = pyqtSignal()
    lose = pyqtSignal()
    voteResult = pyqtSignal()
    disconnect = pyqtSignal()
    kill = pyqtSignal(int)
    promote = pyqtSignal(tuple)
    enableCheat = pyqtSignal(bool)
    vote_promote = pyqtSignal()

    def __init__(self, super_widget:AbstractClientMainWidget):
        super().__init__()
        self.super_widget = super_widget
        self.client = super_widget.client
        self.working = True

    def run(self):
        while self.working:
            if self.client.getChatCount() > 0:
                chat = self.client.readChat()
                self.readChat.emit(chat)
            if self.client.getMsgCount() > 0:
                msg = self.client.readMsg()
                if msg.getNode() == "I":
                    if msg.getChessPieceId() == 1:
                        print("중복된 닉네임 있습니다.")
                    elif msg.getChessPieceId() == 0:
                        print("중복된 닉네임 없습니다.")
                        self.connect.emit()
                elif msg.getNode() == "D":
                    self.client.votePieceTime = False
                    self.client.voteLocationTime = False
                    self.client.votedChessPieceIndex = -1
                    self.client.clearVotes()
                    self.vote_done.emit()
                elif msg.getNode() == "p":
                    self.client.votePieceTime = True
                    self.client.voteLocationTime = False
                    self.client.voteTime = msg.getX()
                    self.vote_piece.emit()
                elif msg.getNode() == "P":
                    self.client.votePieceTime = False
                    self.client.voteLocationTime = True
                    self.client.votedChessPieceIndex = msg.getChessPieceId()
                    self.client.voteTime = msg.getX()
                    self.vote_location.emit()
                elif msg.getNode() == "R":
                    moveData = MoveData()
                    moveData.chess_piece_index = msg.getChessPieceId()
                    moveData.to_x = msg.getX()
                    moveData.to_y = msg.getY()
                    self.update_piece.emit(moveData)
                elif msg.getNode() == "w":
                    self.win.emit()
                elif msg.getNode() == "d":
                    self.draw.emit()
                elif msg.getNode() == "l":
                    self.lose.emit()
                elif msg.getNode() == "m":
                    result = ChessVoteResult(
                        chess_piece_id=msg.getChessPieceId(),
                        x=msg.getX(),
                        y=msg.getY(),
                        client_sock=msg.getClientSock(),
                    )
                    self.client.addVote(result)
                    self.voteResult.emit()
                elif msg.getNode() == "q":
                    self.disconnect.emit()
                elif msg.getNode() == 'b':
                    self.kill.emit(msg.getChessPieceId())
                elif msg.getNode() == 'x':
                    index = msg.getChessPieceId()
                    chessClassIndex = msg.getX()
                    chessClass = ChessClass.getByNum(chessClassIndex)
                    self.promote.emit((index, chessClass))

                elif msg.getNode() == 'z':
                    index = msg.getChessPieceId()
                    if index == 0:
                        self.client.enableCheat = False
                        print("치트 비활성화")
                    else:
                        self.client.enableCheat = True
                        print("치트 활성화")

                elif msg.getNode() == 't':
                    print("폰 말 승급 투표 시간")
                    self.client.promoteIndex = msg.getChessPieceId()
                    self.client.voteTime = msg.getX()
                    self.vote_promote.emit()




    def stop(self):
        self.working = False
        self.quit()
        self.wait(5000)