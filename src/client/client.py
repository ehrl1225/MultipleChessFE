import ctypes
from src.util.common import MyMessage, MoveData
from src.chess.chess_color import ChessColor
from src.chess.chess_piece import ChessPiece
from src.chess.chess_vote_result import ChessVoteResult
from src.chess.chess_history import ChessHistory
import sys

osName= sys.platform

if osName == "win32":
    lib = ctypes.cdll.LoadLibrary("lib/libclient.dll")
elif osName == "darwin":
    # macOS 기준
    lib = ctypes.cdll.LoadLibrary("lib/libclient.dylib")
elif osName == "linux":
    lib = ctypes.cdll.LoadLibrary("lib/libclient.so")


class Client:

    def __init__(self):
        self.color = None
        self.votePieceTime = False
        self.voteLocationTime = False
        self.votes:list[ChessVoteResult] = list()
        self.votedChessPieceIndex = -1
        self.voteTime = 0
        self.histories:list[ChessHistory] = list()
        self.enableCheat = False
        self.promoteIndex = -1

    def votePromoteClass(self, index:int):
        lib.votePromoteClass.argtypes = [ctypes.c_int]
        lib.votePromoteClass(index)

    def getVoteMoveDatas(self):
        moveDatas:list[MoveData] = list()
        for vote in self.votes:
            for moveData in moveDatas:
                if vote.chess_piece_id != moveData.chess_piece_index:
                    continue
                if vote.x != moveData.to_x:
                    continue
                if vote.y != moveData.to_y:
                    continue
                break
            else:
                md = MoveData()
                md.chess_piece_index = vote.chess_piece_id
                md.to_x = vote.x
                md.to_y = vote.y
                moveDatas.append(md)
        return moveDatas

    def getVotePercent(self, moveDatas:list[MoveData]) -> list[float]:
        counts: list[int] = [0 for _ in range(len(moveDatas))]
        percents:list[float] = [0.0 for _ in range(len(moveDatas))]
        for vote in self.votes:
            for moveDataIndex, moveData in enumerate(moveDatas):
                if vote.chess_piece_id != moveData.chess_piece_index:
                    continue
                if vote.x != moveData.to_x:
                    continue
                if vote.y != moveData.to_y:
                    continue
                counts[moveDataIndex]+=1
        totalCount = sum(counts)
        for countIndex, count in enumerate(counts):
            percents[countIndex] = count/totalCount * 100
        return percents

    def clearVotes(self):
        self.votes.clear()

    def initClient(self) -> int:
        lib.init.restype = ctypes.c_int
        return lib.init()

    def setWhite(self):
        self.color = ChessColor.White
        lib.setWhite()

    def setBlack(self):
        self.color = ChessColor.Black
        lib.setBlack()

    def setViewer(self):
        lib.setViewer()

    def setNickname(self, nickname:str):
        lib.setNickName.argtypes = [ctypes.c_char_p]
        nickname_encoding = nickname.encode('utf-8')
        lib.setNickName(ctypes.c_char_p(nickname_encoding))

    def sendChat(self, chat:str):
        lib.sendChat.argtypes = [ctypes.c_char_p]
        chat_encoding = chat.encode('utf-8')
        lib.sendChat(ctypes.c_char_p(chat_encoding))

    def getChatCount(self) -> int:
        lib.getChatCount.restype = ctypes.c_int
        return lib.getChatCount()

    def readChat(self):
        if (self.getChatCount() > 0):
            lib.readChat.restype = ctypes.c_char_p
            chat = lib.readChat()
            return chat.decode('utf-8')
        else:
            return ""


    def getMsgCount(self):
        lib.getMsgCount.restype = ctypes.c_int
        return lib.getMsgCount()

    def readMsg(self):
        if (self.getMsgCount() > 0):
            lib.readMsg.restype = MyMessage
            msg:MyMessage = lib.readMsg()
            return msg

    def votePiece(self, chessPieceIndex:int):
        lib.votePiece.argtypes = [ctypes.c_int]
        lib.votePiece(chessPieceIndex)

    def voteLocation(self, x,y):
        lib.voteLocation.argtypes = [ctypes.c_int, ctypes.c_int]
        lib.voteLocation(x, y)

    def closeSocket(self):
        lib.closeSocket()

    def addVote(self, voteResult:ChessVoteResult):
        for vote in self.votes:
            if vote.client_sock == voteResult.client_sock:
                vote.chess_piece_id = voteResult.chess_piece_id
                vote.x = voteResult.x
                vote.y = voteResult.y
                break
        else:
            self.votes.append(voteResult)

    def getVoteCount(self):
        return len(self.votes)

    def isMyPiece(self, chessPiece:ChessPiece)->bool:
        if self.color == chessPiece.chessColor:
            return True
        else:
            return False

    def addHistory(self, fromMoveData:MoveData, toMoveData:MoveData):
        history:ChessHistory = ChessHistory(fromMoveData, toMoveData)
        self.histories.append(history)

    def sendLoseRequest(self):
        lib.sendLoseRequest()

    def sendDrawRequest(self):
        lib.sendDrawRequest()

def testString():
    str = "Hello"
    str_encoding = str.encode("UTF-8")
    lib.testPrint.argtypes = [ctypes.c_char_p]
    lib.testPrint(ctypes.c_char_p(str_encoding))

def testStruct():
    lib.getTest.restype = MyMessage
    msg = lib.getTest()
    print(msg.color)

def testArr():
    lib.testArr.restype = ctypes.POINTER(ctypes.c_int)
    arr = lib.testArr()

    print(arr[2])


if __name__ == '__main__':
    testArr()