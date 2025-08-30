from src.util.common import MoveData

alpha:list[str] = "A B C D E F G H".split(" ")

class ChessHistory:
    chess_piece_index:int
    from_data:MoveData
    to_data:MoveData

    def __init__(self, from_data: MoveData, to_data: MoveData):
        self.from_data = from_data
        self.to_data = to_data
        self.chess_piece_index = from_data.getChessPieceId()

    def locationString(self, x, y) -> str:
        return f"{alpha[x - 1]}{y}"

    def indexString(self):
        if self.chess_piece_index in range(0,8):
            return f"{self.chess_piece_index+1}WP"
        elif self.chess_piece_index == 8:
            return "LWR"
        elif self.chess_piece_index == 9:
            return "RWR"
        elif self.chess_piece_index == 10:
            return "LWN"
        elif self.chess_piece_index == 11:
            return "RWN"
        elif self.chess_piece_index == 12:
            return "LWB"
        elif self.chess_piece_index == 13:
            return "RWB"
        elif self.chess_piece_index == 14:
            return "WK"
        elif self.chess_piece_index == 15:
            return "WQ"
        elif self.chess_piece_index in range(16,24):
            return f"{self.chess_piece_index-15}BP"
        elif self.chess_piece_index == 24:
            return "LBR"
        elif self.chess_piece_index == 25:
            return "RBR"
        elif self.chess_piece_index == 26:
            return "LBN"
        elif self.chess_piece_index == 27:
            return "RBN"
        elif self.chess_piece_index == 28:
            return "LBB"
        elif self.chess_piece_index == 29:
            return "RBB"
        elif self.chess_piece_index == 30:
            return "BK"
        elif self.chess_piece_index == 31:
            return "BQ"


    def fromLocationString(self) -> str:
        return self.locationString(self.from_data.getX(), self.from_data.getY())

    def toLocationString(self) -> str:
        return self.locationString(self.to_data.getX(), self.to_data.getY())