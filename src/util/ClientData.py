from src.chess.chess_color import ChessColor

class ClientData:

    def __init__(self, client_socket:int, client_nickname:str, color:ChessColor):
        self.client_socket = client_socket
        self.client_nickname = client_nickname
        self.color = color

    @staticmethod
    def new():
        return ClientData(0,"",ChessColor.NonColor)