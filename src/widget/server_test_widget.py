from PyQt6.QtWidgets import QWidget, QRadioButton, QPushButton, QVBoxLayout, QLabel, QHBoxLayout
from PyQt6.QtCore import pyqtSlot, QTimer
from functools import partial
from src.abstract_classes.abstract_server_main_widget import AbstractServerMainWidget
from src.widget.my_time_spinbox import MyTimeSpinBox


class ServerTestWidget(QWidget):
    def __init__(self, super_wg: AbstractServerMainWidget):
        super().__init__()
        self.super_wg = super_wg
        self.server = super_wg.server
        self.worker = super_wg.server_worker
        self.timer = QTimer(self)
        self.autoMode = False
        self.initUI()

    def initUI(self):
        self.whitePieceSelectRadioButton = QRadioButton('White Piece', self)
        self.whiteLocationSelectRadioButton = QRadioButton('White Location', self)
        self.whiteSendRadioButton = QRadioButton('White Send', self)
        self.blackPieceSelectRadioButton = QRadioButton('Black Piece', self)
        self.blackLocationSelectRadioButton = QRadioButton('Black Location', self)
        self.blackSendRadioButton = QRadioButton('Black Send', self)
        self.radioButtons = [self.whitePieceSelectRadioButton, self.whiteLocationSelectRadioButton,
                             self.whiteSendRadioButton, self.blackPieceSelectRadioButton,
                             self.blackLocationSelectRadioButton, self.blackSendRadioButton]
        self.sendButton = QPushButton('Send')
        self.voteCount = QLabel('Vote Count:0')
        self.autoButton = QPushButton('Auto')
        self.whiteWinBtn = QPushButton('White Win')
        self.blackWinBtn = QPushButton('Black Win')
        self.drawBtn = QPushButton('Draw')
        self.autoTimer = MyTimeSpinBox(self)
        self.killAllBlacksBtn = QPushButton("Kill all black")
        self.enableCheatBtn = QPushButton("Enable Cheat")
        self.disableCheatBtn = QPushButton("Disable Cheat")

        self.setUI()

        hbox = QHBoxLayout()
        hbox.addWidget(self.autoTimer)
        hbox.addWidget(self.autoButton)

        vbox = QVBoxLayout()
        for radio in self.radioButtons:
            vbox.addWidget(radio)
        vbox.addWidget(self.voteCount)
        vbox.addWidget(self.whiteWinBtn)
        vbox.addWidget(self.blackWinBtn)
        vbox.addWidget(self.drawBtn)
        vbox.addWidget(self.sendButton)
        vbox.addLayout(hbox)
        vbox.addWidget(self.killAllBlacksBtn)

        btnHbox = QHBoxLayout()
        btnHbox.addWidget(self.enableCheatBtn)
        btnHbox.addWidget(self.disableCheatBtn)
        vbox.addLayout(btnHbox)

        self.setLayout(vbox)
        self.setWindowTitle("Server Test")
        self.move(1010, 300)
        self.setFixedSize(400, 500)

    def setUI(self):
        self.whitePieceSelectRadioButton.setChecked(True)
        self.sendButton.pressed.connect(self.send)
        self.worker.voted.connect(self.setVoteCount)
        self.whiteWinBtn.pressed.connect(self.whiteWin)
        self.blackWinBtn.pressed.connect(self.blackWin)
        self.drawBtn.pressed.connect(self.draw)
        self.timer.setInterval(60000)
        self.timer.start()
        self.timer.timeout.connect(self.timerSend)
        self.autoTimer.valueChanged.connect(self.setInterval)
        self.autoButton.pressed.connect(self.toggle_autoMode)
        self.killAllBlacksBtn.pressed.connect(self.server.killAllBlack)
        self.enableCheatBtn.pressed.connect(partial(self.enableCheat, True))
        self.disableCheatBtn.pressed.connect(partial(self.enableCheat, False))

    def enableCheat(self, state:bool):
        self.server.enableCheat(state)

    def toggle_autoMode(self):
        self.autoMode = not self.autoMode
        if self.autoMode:
            self.autoButton.setText('stop')
        else:
            self.autoButton.setText('auto')


    def setInterval(self):
        self.timer.setInterval(self.autoTimer.value() * 1000)

    def timerSend(self):
        if self.autoMode:
            self.send()

    def getCheckedRadio(self)->int:
        for radioIndex, radio in enumerate(self.radioButtons):
            if radio.isChecked():
                return radioIndex
        return 0

    def send(self):
        index = self.getCheckedRadio()
        if index == 0:
            promoteIndex = self.server.chess.chessBoard.getPromotablePieceIndex()
            if promoteIndex != -1:
                self.server.sendPromote(promoteIndex)
            self.server.sendWhitePieceSelect(self.autoTimer.value())
        elif index == 1:
            self.server.setMostVotedPieceIndex()
            self.server.sendWhiteDoneVote()
            self.server.sendWhiteLocationSelect(self.autoTimer.value())
        elif index == 2:
            self.server.sendMostVote()
            self.server.sendWhiteDoneVote()
            promotableIndex = self.server.chess.chessBoard.getPromotablePieceIndex()
            if promotableIndex != -1:
                self.server.sendWhitePromoteSelect(promotableIndex, self.autoTimer.value())
        elif index == 3:
            promoteIndex = self.server.chess.chessBoard.getPromotablePieceIndex()
            if promoteIndex != -1:
                self.server.sendPromote(promoteIndex)
            self.server.sendBlackPieceSelect(self.autoTimer.value())
        elif index == 4:
            self.server.setMostVotedPieceIndex()
            self.server.sendBlackDoneVote()
            self.server.sendBlackLocationSelect(self.autoTimer.value())
        elif index == 5:
            self.server.sendMostVote()
            self.server.sendBlackDoneVote()
            promoteIndex = self.server.chess.chessBoard.getPromotablePieceIndex()
            if promoteIndex != -1:
                self.server.sendBlackPromoteSelect(promoteIndex, self.autoTimer.value())

        index = (index + 1) % len(self.radioButtons)
        self.radioButtons[index].setChecked(True)

    def whiteWin(self):
        self.server.sendWhiteWin()
        self.server.sendBlackLose()
        self.server.chess.chessBoard.initChessPieces()

    def blackWin(self):
        self.server.sendBlackWin()
        self.server.sendWhiteLose()
        self.server.chess.chessBoard.initChessPieces()

    def draw(self):
        self.server.sendDraw()
        self.server.chess.chessBoard.initChessPieces()

    @pyqtSlot(int)
    def setVoteCount(self, voteCount):
        self.voteCount.setText(f"Vote Count:{voteCount}")