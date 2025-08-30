from PyQt6.QtGui import QColor, QPixmap
from PyQt6.QtWidgets import QWidget, QHBoxLayout, QVBoxLayout, QTableWidget, QTableWidgetItem, QLabel, QPushButton, \
    QTextBrowser, QTabWidget, QLineEdit, QMessageBox
from PyQt6.QtCore import pyqtSlot, pyqtSignal, QTimer
from src.abstract_classes.abstract_client_chess_widget import AbstractClientChessWidget
from src.chess.chess_board import ChessBoard
from src.chess.chess_piece import ChessPiece
from src.client.client_worker import ClientWorker
from src.abstract_classes.abstract_client_main_widget import AbstractClientMainWidget
from src.chess.chess import Chess
from src.chess.chess_class import ChessClass
from src.chess.chess_color import ChessColor
from functools import partial
from src.chess.chess_vote_result import ChessVoteResult
from src.widget.chess_board_widget import ChessBoardWidget
from src.util.common import MoveData
from src.widget.client_promote_widget import ClientPromoteWidget

'''
brown = 174, 138, 104
yellow = 236, 218, 185
'''

history_h_labels:list[str] = ["체스 말", "from", "to"]
result_h_labels:list[str] = ["체스 말","to","확률"]
alpha:list[str] = "A B C D E F G H".split(" ")

class ClientChessWidget(AbstractClientChessWidget):
    closed = pyqtSignal()

    def __init__(self, super_wg:AbstractClientMainWidget):
        super().__init__()
        self.super_wg:AbstractClientMainWidget = super_wg
        self.chess = Chess()
        self.worker = self.super_wg.worker
        self.client = self.super_wg.client
        self.timer = QTimer(self)
        self.timeCount = 0
        self.initUI()

    def initUI(self):
        self.chess_board = ChessBoardWidget(self.chess.getChessBoard())
        self.turn_lb = QLabel()
        self.color_lb = QLabel()
        self.history_table = QTableWidget()
        self.exit_btn = QPushButton("Exit")
        self.text_tb = QTextBrowser(self)
        self.tab = QTabWidget(self)
        self.result_table= QTableWidget()
        self.text_le = QLineEdit()
        self.send_btn = QPushButton("Send")
        self.draw_btn = QPushButton("무승부 신청")
        self.lose_btn = QPushButton("패배 신청")
        self.timer_lb = QLabel()
        self.promote_wg = ClientPromoteWidget(self.client)

        self.setUI()

        main_hbox = QHBoxLayout()

        board_vbox = QVBoxLayout()
        board_vbox.addWidget(self.turn_lb)
        board_vbox.addWidget(self.timer_lb)
        board_vbox.addWidget(self.chess_board)
        main_hbox.addLayout(board_vbox, 5)

        send_hbox = QHBoxLayout()
        send_hbox.addWidget(self.text_le,3)
        send_hbox.addWidget(self.send_btn,1)

        btn_hbox = QHBoxLayout()
        btn_hbox.addWidget(self.draw_btn,1)
        btn_hbox.addWidget(self.lose_btn,1)

        vbox = QVBoxLayout()
        vbox.addWidget(self.color_lb)
        vbox.addWidget(self.tab)
        vbox.addLayout(btn_hbox)
        vbox.addWidget(self.text_tb)
        vbox.addLayout(send_hbox)
        vbox.addWidget(self.exit_btn)

        main_hbox.addLayout(vbox, 2)

        self.setLayout(main_hbox)

    def setUI(self):
        self.history_table.setRowCount(10)
        self.history_table.setColumnCount(3)
        self.history_table.setHorizontalHeaderLabels(history_h_labels)

        self.result_table.setRowCount(10)
        self.result_table.setColumnCount(3)
        self.result_table.setHorizontalHeaderLabels(result_h_labels)

        self.tab.addTab(self.result_table, "Result")
        self.tab.addTab(self.history_table, "History")

        self.setGeometry(0,0,1250,1000)

        self.text_le.returnPressed.connect(self.sendChat)
        self.send_btn.pressed.connect(self.sendChat)
        self.worker.readChat.connect(self.showChat)
        self.worker.update_piece.connect(self.setChessBoard)
        self.chess_board.doubleClicked.connect(self.doubleClicked)
        self.exit_btn.pressed.connect(self.close)
        self.worker.disconnect.connect(self.close)
        self.worker.voteResult.connect(self.setResultTable)
        self.worker.win.connect(self.showWin)
        self.worker.lose.connect(self.showLose)
        self.worker.draw.connect(self.showDraw)
        self.worker.vote_piece.connect(self.setVotePiece)
        self.worker.vote_location.connect(self.setVoteLocation)
        self.worker.vote_done.connect(self.setVoteDone)
        self.worker.kill.connect(self.kill)
        self.worker.promote.connect(self.promote)
        self.worker.vote_promote.connect(self.votePromote)
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.timerWork)
        self.draw_btn.pressed.connect(self.client.sendDrawRequest)
        self.lose_btn.pressed.connect(self.client.sendLoseRequest)

    def votePromote(self):
        self.promote_wg.setColor(self.client.color)
        self.promote_wg.show()

    @pyqtSlot(tuple)
    def promote(self, data):
        index, chess_class = data
        self.chess_board.promotePiece(index, chess_class)
        self.promote_wg.close()

    @pyqtSlot(int)
    def kill(self, index):
        self.chess_board.kill(index)

    def timerWork(self):
        if self.timeCount == 0:
            self.timer.stop()
        else:
            self.timeCount -= 1
            minute = self.timeCount // 60
            second = self.timeCount % 60
            self.timer_lb.setText(f"{minute}분 {second}초 남음")


    def setChessColor(self):
        if self.client.color == ChessColor.White:
            self.chess_board.chessColor = ChessColor.White
            self.color_lb.setText("백팀")
        elif self.client.color == ChessColor.Black:
            self.chess_board.chessColor = ChessColor.Black
            self.color_lb.setText("흑팀")
        elif self.client.color == ChessColor.NonColor:
            self.chess_board.chessColor = ChessColor.NonColor
            self.color_lb.setText("관전")

    @pyqtSlot(str)
    def showChat(self, chat:str):
        self.text_tb.append(chat)

    def sendChat(self):
        self.super_wg.client.sendChat(self.text_le.text())
        self.text_le.clear()

    @pyqtSlot(tuple)
    def doubleClicked(self, location):
        x,y = location
        if self.client.votePieceTime:
            chessPiece = self.chess.getChessBoard().getChessPieceByLocation(x,y)
            if chessPiece is not None and chessPiece.chessColor == self.client.color:
                possibleLocations = self.chess.chessBoard.moveableLocations(chessPiece)
                if len(possibleLocations)>0:
                    self.text_tb.append(f"{Chess.indexString(chessPiece.index)}가 선택되었습니다.")
                    self.client.votePiece(chessPiece.index)
        elif self.client.voteLocationTime:
            if not self.client.enableCheat:
                chessPiece = self.chess.getChessBoard().getChessPieceByIndex(self.client.votedChessPieceIndex)
                if chessPiece is not None:
                    for location in self.chess.chessBoard.moveableLocations(chessPiece):
                        if location.x == x and location.y == y:
                            self.text_tb.append(f"{self.locationString(x, y)}가 선택되었습니다.")
                            self.client.voteLocation(x,y)
                            break
            else:
                self.text_tb.append(f"{self.locationString(x,y)}가 선택되었습니다.")
                self.client.voteLocation(x, y)


    @pyqtSlot(MoveData)
    def setChessBoard(self, move_data:MoveData):
        chessPiece = self.chess.chessBoard.getChessPieceByIndex(move_data.getChessPieceId())
        from_move_data = MoveData()
        from_move_data.chess_piece_index = chessPiece.index
        from_move_data.to_x = chessPiece.x
        from_move_data.to_y = chessPiece.y
        self.client.addHistory(from_move_data, move_data)
        self.chess_board.movePiece(
            move_data.getChessPieceId(),
            move_data.getX(),
            move_data.getY()
        )
        self.history_table.clear()
        self.history_table.setColumnCount(3)
        self.history_table.setRowCount(len(self.client.histories))
        for historyIndex, history in enumerate(self.client.histories):
            index_item = QTableWidgetItem()
            from_item = QTableWidgetItem()
            to_item = QTableWidgetItem()
            index_item.setText(f"{history.indexString()}")
            from_item.setText(f"{history.fromLocationString()}")
            to_item.setText(f"{history.toLocationString()}")
            self.history_table.setItem(historyIndex, 0,index_item)
            self.history_table.setItem(historyIndex, 1,from_item)
            self.history_table.setItem(historyIndex, 2,to_item)


    def setResultTable(self):
        self.result_table.clear()
        self.result_table.setColumnCount(3)
        self.result_table.setHorizontalHeaderLabels(result_h_labels)
        moveDatas = self.client.getVoteMoveDatas()
        self.result_table.setRowCount(len(moveDatas))
        percents = self.client.getVotePercent(moveDatas)
        for moveDataIndex, moveData in enumerate(moveDatas):
            percent = percents[moveDataIndex]
            chessBoard = self.chess.getChessBoard()
            if self.client.votePieceTime :
                chessPiece = chessBoard.getChessPieceByIndex(moveData.chess_piece_index)
            elif self.client.voteLocationTime:
                chessPiece = chessBoard.getChessPieceByIndex(self.client.votedChessPieceIndex)
            else:
                chessPiece = chessBoard.getChessPieceByIndex(self.client.votedChessPieceIndex)
            from_item = QTableWidgetItem()
            to_item = QTableWidgetItem()
            percent_item = QTableWidgetItem()
            from_item.setText(Chess.indexString(chessPiece.index))
            if self.client.voteLocationTime:
                to_item.setText(self.locationString(moveData.to_x, moveData.to_y))
            percent_item.setText(f"{percent:.2f}")
            self.result_table.setItem(moveDataIndex, 0, from_item)
            self.result_table.setItem(moveDataIndex, 1, to_item)
            self.result_table.setItem(moveDataIndex, 2, percent_item)


    def locationString(self, x, y)->str:
        return f"{alpha[x-1]}{y}"

    def showWin(self):
        QMessageBox.about(self, "체스 결과", "승리했습니다!")
        self.chess_board.clearImages()
        self.chess_board.initBoard()
        self.chess.chessBoard.initChessPieces()
        self.history_table.clearContents()
        self.close()

    def showLose(self):
        QMessageBox.about(self, "체스 결과", "패배했습니다.")
        self.chess_board.clearImages()
        self.chess_board.initBoard()
        self.chess.chessBoard.initChessPieces()
        self.history_table.clearContents()
        self.close()

    def showDraw(self):
        QMessageBox.about(self, "체스 결과", "비겼습니다.")
        self.chess_board.clearImages()
        self.chess_board.initBoard()
        self.chess.chessBoard.initChessPieces()
        self.history_table.clearContents()
        self.close()

    def setVotePiece(self):
        self.timeCount = self.client.voteTime
        self.timer.start()
        self.turn_lb.setText("체스 말 선택 시간")

    def setVoteLocation(self):
        self.timeCount = self.client.voteTime
        self.timer.start()
        self.chess_board.selectPiece(self.client.votedChessPieceIndex)
        self.turn_lb.setText("체스 위치 선택 시간")

    def setVoteDone(self):
        self.turn_lb.setText("투표 종료")
        self.result_table.clearContents()

    def closeEvent(self, event):
        self.client.closeSocket()
        self.closed.emit()
        self.chess_board.initBoard()
        event.accept()
