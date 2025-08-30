from PyQt6.QtCore import pyqtSlot
from PyQt6.QtGui import QPixmap
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from functools import partial
from src.chess.chess_class import ChessClass
from src.chess.chess_color import ChessColor
import os

from src.client.client import Client

baseUrl = os.getcwd()

chessClasses = [ChessClass.ROOK, ChessClass.KNIGHT, ChessClass.BISHOP, ChessClass.QUEEN]

class ClientPromoteWidget(QWidget):
    def __init__(self, client: Client, parent=None):
        super().__init__()
        self.client = client
        self.initUI()

    def initUI(self):
        vbox = QHBoxLayout()
        self.rook_lb = QLabel()
        self.knight_lb = QLabel()
        self.bishop_lb = QLabel()
        self.queen_lb = QLabel()

        self.chessPiece_lbs = [self.rook_lb, self.knight_lb, self.bishop_lb, self.queen_lb]
        self.btns = [QPushButton("선택") for i in range(4)]

        for i in range(4):
            hbox = QVBoxLayout()
            hbox.addWidget(self.chessPiece_lbs[i])
            hbox.addWidget(self.btns[i])
            vbox.addLayout(hbox)
            self.btns[i].pressed.connect(partial(self.votePromoteClass, i))

        self.setLayout(vbox)

    @pyqtSlot(int)
    def votePromoteClass(self, index):
        chessClass = chessClasses[index]
        self.client.votePromoteClass(chessClass.value)

    def setColor(self, color: ChessColor):
        for index, chessPiece_lb in enumerate(self.chessPiece_lbs):
            chessClass = chessClasses[index]
            imageUrl = self.getImageUrl(chessClass, color)
            pixmap = self.getImage(imageUrl)
            chessPiece_lb.setPixmap(pixmap)

    def getImage(self, url: str):
        pixmap = QPixmap(url)
        return pixmap

    def getImageUrl(self, chessClass:ChessClass, chessColor:ChessColor):
        if chessColor == ChessColor.White:
            if chessClass == ChessClass.PAWN:
                return os.path.join(baseUrl ,"assets/pieces/wp.png")
            elif chessClass == ChessClass.ROOK:
                return os.path.join(baseUrl, "assets/pieces/wr.png")
            elif chessClass == ChessClass.KNIGHT:
                return os.path.join(baseUrl, "assets/pieces/wn.png")
            elif chessClass == ChessClass.BISHOP:
                return os.path.join(baseUrl, "assets/pieces/wb.png")
            elif chessClass == ChessClass.QUEEN:
                return os.path.join(baseUrl,  "assets/pieces/wq.png")
            elif chessClass == ChessClass.KING:
                return os.path.join(baseUrl,  "assets/pieces/wk.png")
            else:
                return ""
        elif chessColor == ChessColor.Black:
            if chessClass == ChessClass.PAWN:
                return os.path.join(baseUrl,  "assets/pieces/bp.png")
            elif chessClass == ChessClass.ROOK:
                return os.path.join(baseUrl, "assets/pieces/br.png")
            elif chessClass == ChessClass.KNIGHT:
                return os.path.join(baseUrl, "assets/pieces/bn.png")
            elif chessClass == ChessClass.BISHOP:
                return os.path.join(baseUrl, "assets/pieces/bb.png")
            elif chessClass == ChessClass.QUEEN:
                return os.path.join(baseUrl, "assets/pieces/bq.png")
            elif chessClass == ChessClass.KING:
                return os.path.join(baseUrl, "assets/pieces/bk.png")
            else:
                return ""
        else:
            return ""