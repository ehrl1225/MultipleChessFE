import ctypes

from src.chess.chess import Chess
from src.chess.chess_class import ChessClass
from src.chess.chess_promote_vote import ChessPromoteVote
from src.chess.chess_vote_result import ChessVoteResult
from src.util.common import *
from src.util.ClientData import ClientData
import sys

osName= sys.platform

if osName == "win32":
    lib = ctypes.cdll.LoadLibrary("../lib/libserver.dll")
elif osName == "darwin":
    # macOS 기준
    lib = ctypes.cdll.LoadLibrary("../lib/libserver.dylib")
elif osName == "linux":
    lib = ctypes.cdll.LoadLibrary("../lib/libserver.so")

class Server:

    def __init__(self):
        self.vote_index:int = -1
        self.clients:list[ClientData] = list()
        self.voteCount:int = 0
        self.votes:list[ChessVoteResult] = list()
        self.mostVotedPieceIndex:int = -1
        self.chess = Chess()
        self.promoteVote:list[ChessPromoteVote] = list()
        self.promoted = False

    def addPromoteVote(self, vote:ChessPromoteVote):
        for v in self.promoteVote:
            if v.client_sock == vote.client_sock:
                v.chessClass = vote.chessClass
                break
        else:
            self.promoteVote.append(vote)

    def getMostVotedClass(self) -> ChessClass:
        data:dict[ChessClass, int] = dict()
        if len(self.promoteVote) == 0:
            return ChessClass.QUEEN
        max_chessClass:ChessClass = self.promoteVote[0].chessClass
        data[self.promoteVote[0].chessClass] = 1
        for v in self.promoteVote[1:]:
            if v.chessClass in data:
                data[v.chessClass] +=1
                if data[v.chessClass] >= data[max_chessClass]:
                    max_chessClass = v.chessClass
            else:
                data[v.chessClass] = 1
        return max_chessClass

    def sendPromote(self, index:int):
        chessClass = self.getMostVotedClass()
        lib.sendPromote.argtypes = [ctypes.c_int, ctypes.c_int]
        lib.sendPromote(index, chessClass.value)

    def sendWhitePromoteSelect(self,index:int, timer:int):
        lib.sendWhitePromoteSelect.argtypes = [ctypes.c_int, ctypes.c_int]
        lib.sendWhitePromoteSelect(index, timer)

    def sendBlackPromoteSelect(self, index:int, timer:int):
        lib.sendBlackPromoteSelect.argtypes = [ctypes.c_int, ctypes.c_int]
        lib.sendBlackPromoteSelect(index, timer)

    def enableCheat(self, state:bool):
        lib.enableCheat.argtypes = [ctypes.c_bool]
        lib.enableCheat(state)


    def addVote(self, voteResult:ChessVoteResult):
        for vote in self.votes:
            if vote.client_sock == voteResult.client_sock:
                vote.chess_piece_id = voteResult.chess_piece_id
                vote.x = voteResult.x
                vote.y = voteResult.y
                break
        else:
            self.votes.append(voteResult)

    def initServer(self):
        lib.init()

    def startServer(self):
        lib.start()

    def stopServer(self):
        lib.stop()

    def sendChat(self, chat:str):
        chat_encoding = chat.encode("utf-8")
        lib.sendChat.argtypes = [ctypes.c_char_p]
        lib.sendChat(ctypes.c_char_p(chat_encoding))

    def getClientCount(self) -> int:
        lib.getClientCount.restype = ctypes.c_int
        count:ctypes.c_int = lib.getClientCount()
        return count

    def getClientNickname(self, client_sock:int) -> str:
        c_index = ctypes.c_int(client_sock)
        lib.getClientNickname.argtypes = [ctypes.c_int]
        lib.getClientNickname.restype = ctypes.c_char_p
        encodedNickname:ctypes.c_char_p = lib.getClientNickname(c_index)
        return encodedNickname.decode("utf-8")

    def printTest(self):
        lib.getText.restype = ctypes.c_char_p
        text:ctypes.c_char_p = lib.getText()
        print(text.decode("utf-8"))

    def sendWhitePieceSelect(self, timer:int):
        self.vote_index = 0
        lib.sendWhitePieceSelect.argtypes = [ctypes.c_int]
        lib.sendWhitePieceSelect(timer)

    def sendWhiteLocationSelect(self, timer:int):
        self.vote_index = 1
        lib.sendWhiteLocationSelect.argtypes = [ctypes.c_int]
        lib.sendWhiteLocationSelect(timer)

    def sendBlackPieceSelect(self, timer:int):
        self.vote_index = 2
        lib.sendBlackPieceSelect.argtypes = [ctypes.c_int]
        lib.sendBlackPieceSelect(timer)

    def sendBlackLocationSelect(self, timer:int):
        self.vote_index = 3
        lib.sendBlackLocationSelect.argtypes = [ctypes.c_int]
        lib.sendBlackLocationSelect(timer)

    def sendWhiteDoneVote(self):
        self.vote_index = -1
        lib.sendWhiteDoneVote()

    def sendBlackDoneVote(self):
        self.vote_index = -1

        lib.sendBlackDoneVote()

    def getClients(self):
        lib.getClients.restype = ctypes.POINTER(ctypes.c_int)
        clients:ctypes.POINTER[ctypes.c_int] = lib.getClients()
        return [clients[i] for i in range(self.getClientCount())]

    def getClientNicknames(self):
        lib.getClientNickname.restype = ctypes.POINTER(ctypes.c_char_p)
        nicknames:ctypes.POINTER(ctypes.c_char_p) = lib.getClientNicknames()
        return nicknames.getArray()

    def closeClient(self, client_socket):
        lib.closeClient.argtypes = [ctypes.c_int]
        lib.closeClient(client_socket)

    def isUpdated(self):
        lib.isUpdated.restype = ctypes.c_bool
        return lib.isUpdated()

    def getBoard(self):
        lib.getBoard.restype = Board
        return lib.getBoard()

    def getMessageCount(self):
        lib.getMessageCount.restype = ctypes.c_int
        count:ctypes.c_int = lib.getMessageCount()
        return count

    def getChatCount(self):
        lib.getChatCount.restype = ctypes.c_int
        count:ctypes.c_int = lib.getChatCount()
        return count

    def readMessage(self):
        lib.readMessage.restype = MyMessage
        message:MyMessage = lib.readMessage()
        return message

    def getClientData(self):
        return self.clients

    def getVoteCount(self):
        lib.getVoteCount.restype = ctypes.c_int
        count:ctypes.c_int = lib.getVoteCount()
        return count

    def getMostVote(self)->MoveData:
        lib.getMostVote.restype = MoveData
        vote = lib.getMostVote()
        return vote

    def setMostVotedPieceIndex(self):
        lib.setMostVotedPieceIndex()

    def sendVoteResult(self):
        lib.sendVoteResult()

    def isAllVoted(self):
        lib.isAllVoted.restype = ctypes.c_bool
        return lib.isAllVoted()

    def setVoteIndex(self, index:int):
        lib.setVoteIndex.argtypes = [ctypes.c_int]
        lib.setVoteIndex(index)

    def getWhiteTeam(self):
        lib.getWhiteTeam.restype = ctypes.POINTER(ctypes.c_int)
        whiteTeam = lib.getWhiteTeam()
        return [whiteTeam[i] for i in range(self.getWhiteTeamCount())]

    def getBlackTeam(self):
        lib.getBlackTeam.restype = ctypes.POINTER(ctypes.c_int)
        blackTeam:ctypes.POINTER(ctypes.c_char_p) = lib.getBlackTeam()
        return [blackTeam[i] for i in range(self.getBlackTeamCount())]

    def getWhiteTeamCount(self)->int:
        lib.getWhiteTeamCount.restype = ctypes.c_int
        count:ctypes.c_int = lib.getWhiteTeamCount()
        return count

    def getBlackTeamCount(self) -> int:
        lib.getBlackTeamCount.restype = ctypes.c_int
        count:ctypes.c_int = lib.getBlackTeamCount()
        return count

    def getClientColor(self, client_sock:int):
        lib.getClientColor.argtypes = [ctypes.c_int]
        lib.getClientColor.restype = ctypes.c_int
        color:int = lib.getClientColor(ctypes.c_int(client_sock))
        return color

    def setClientNickname(self, client_sock:int, nickname:str):
        for i in self.clients:
            if i.client_socket == client_sock:
                i.client_nickname = nickname
                break
        else:
            clientData = ClientData.new()
            clientData.client_socket = client_sock
            clientData.client_nickname = nickname
            self.clients.append(clientData)

    def setClientColor(self, client_sock:int, color:ChessColor):
        for i in self.clients:
            if i.client_socket == client_sock:
                i.color = color
                break
        else:
            clientData = ClientData.new()
            clientData.client_socket = client_sock
            clientData.color = color
            self.clients.append(clientData)

    def removeClient(self, client_sock:int):
        for i in self.clients:
            if i.client_socket == client_sock:
                self.clients.remove(i)

    def sendWhiteWin(self):
        lib.sendWhiteWin()

    def sendWhiteLose(self):
        lib.sendWhiteLose()

    def sendBlackWin(self):
        lib.sendBlackWin()

    def sendBlackLose(self):
        lib.sendBlackLose()

    def sendDraw(self):
        lib.sendDraw()

    def readChat(self):
        lib.readChat.restype = ctypes.c_char_p
        return lib.readChat().decode('utf-8')

    def sendMostVote(self):
        chessboard = self.chess.chessBoard
        moveData = self.getMostVote()
        chessboard.moveChessPiece(moveData.getChessPieceId(), moveData.getX(), moveData.getY())
        lib.sendMostVote()
        if chessboard.isWhiteKingDead():
            self.sendBlackWin()
            self.sendWhiteLose()
        elif chessboard.isBlackKingDead():
            self.sendWhiteWin()
            self.sendBlackLose()
        elif chessboard.isStaleMate():
            self.sendDraw()
        else:
            return
        chessboard.initChessPieces()


    def allLDVoted(self) -> bool:
        lib.allLDVoted.restype = ctypes.c_bool
        return lib.allLDVoted()

    def getWhiteLoseCount(self):
        lib.getWhiteLoseCount.restype = ctypes.c_int
        count:ctypes.c_int = lib.getWhiteLoseCount()
        return count

    def getBlackLoseCount(self):
        lib.getBlackLoseCount.restype = ctypes.c_int
        count:ctypes.c_int = lib.getBlackLoseCount()
        return count

    def getDrawCount(self):
        lib.getDrawCount.restype = ctypes.c_int
        count:ctypes.c_int = lib.getDrawCount()
        return count

    def ldvoteWork(self):
        whiteClientCount = self.getWhiteTeamCount()
        blackClientCount = self.getBlackTeamCount()
        whiteLoseCount = self.getWhiteLoseCount()
        blackLoseCount = self.getBlackLoseCount()
        colorCount = whiteClientCount + blackClientCount
        drawCount = self.getDrawCount()
        if self.allLDVoted():
            if whiteClientCount == whiteLoseCount and whiteClientCount != 0:
                self.sendBlackWin()
                self.sendWhiteLose()
            if blackClientCount == blackLoseCount and blackClientCount != 0:
                self.sendWhiteWin()
                self.sendBlackLose()
            if colorCount == drawCount and drawCount != 0:
                self.sendDraw()

    def killAllBlack(self):
        lib.killAllBlack()
        chessboard = self.chess.chessBoard
        for chessPiece in chessboard.chessPieces[16:]:
            if chessPiece.chessClass != ChessClass.KING:
                chessPiece.isDead = True



if __name__ == '__main__':
    pass