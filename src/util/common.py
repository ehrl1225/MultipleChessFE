import ctypes
from src.chess.chess_color import ChessColor


nickname = ctypes.c_char * 101
msg_type = ctypes.c_char * 513

class MyMessage(ctypes.Structure):
    _pack_ = 1
    _fields_ = [
        ('node', ctypes.c_char),
        ('color', ctypes.c_int),
        ('chess_piece_id', ctypes.c_int),
        ('x', ctypes.c_int),
        ('y', ctypes.c_int),
        ('nickname', nickname),
        ('msg', msg_type),
        ('client_sock', ctypes.c_int)
    ]
    node: ctypes.c_char
    color: ctypes.c_int
    chess_piece_id: ctypes.c_int
    x: ctypes.c_int
    y: ctypes.c_int
    nickname: nickname
    msg: msg_type
    client_sock: ctypes.c_int

    def getNode(self) -> str:
        return self.node.decode("utf-8")

    def getColor(self) -> ChessColor:
        if (self.color == 0):
            return ChessColor.White
        elif (self.color == 1):
            return ChessColor.Black
        else:
            return ChessColor.NonColor

    def getChessPieceId(self) -> int:
        return self.chess_piece_id

    def getX(self) -> int:
        return self.x

    def getY(self) -> int:
        return self.y

    def getNickname(self) -> str:
        return self.nickname.decode("utf-8")

    def getMsg(self) -> str:
        return self.msg.decode("utf-8")

    def getClientSock(self) -> float:
        return self.client_sock;

class Piece(ctypes.Structure):
    _fields_ = [
        ('chess_piece_index', ctypes.c_int),
        ('color_num', ctypes.c_int),
        ('class_num', ctypes.c_int),
        ('x', ctypes.c_int),
        ('y', ctypes.c_int),
    ]
    chess_piece_index: ctypes.c_int
    color: ctypes.c_int
    class_num: ctypes.c_int
    x: ctypes.c_int
    y: ctypes.c_int

class Board(ctypes.Structure):
    _fields_ = [
        ('pieces', Piece * 32),
    ]
    pieces: Piece*32

class MoveData(ctypes.Structure):
    _fields_ = [
        ('chess_piece_index', ctypes.c_int),
        ('to_x', ctypes.c_int),
        ('to_y', ctypes.c_int)
    ]
    chess_piece_index: ctypes.c_int
    to_x: ctypes.c_int
    to_y: ctypes.c_int

    def getChessPieceId(self) -> int:
        return self.chess_piece_index
    def getX(self) -> int:
        return self.to_x
    def getY(self) -> int:
        return self.to_y

    def copy(self) -> 'MoveData':
        return MoveData(self.chess_piece_index, self.to_x, self.to_y)


if __name__ == '__main__':
    msg = MyMessage()
    print(msg.color)
