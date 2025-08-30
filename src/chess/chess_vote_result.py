

class ChessVoteResult:
    """
    구조체처럼 사용할 예정
    """
    def __init__(self, chess_piece_id:int, x:int, y:int, client_sock:int):
        self.chess_piece_id = chess_piece_id
        self.x = x
        self.y = y
        self.client_sock = client_sock

