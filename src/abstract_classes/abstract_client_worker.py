from PyQt6.QtCore import QThread, pyqtSignal

from src.chess.chess_class import ChessClass
from src.chess.chess_vote_result import ChessVoteResult
from src.util.common import MoveData

class AbstractClientWorker(QThread):
    """
    그냥 어노테이션과 circular import를 방지하기 위해 만듬
    """
    readChat:pyqtSignal(str)
    connect: pyqtSignal()
    vote_done : pyqtSignal()
    vote_piece : pyqtSignal()
    vote_location : pyqtSignal()
    update_piece : pyqtSignal(MoveData)
    win : pyqtSignal()
    draw : pyqtSignal()
    lose : pyqtSignal()
    voteResult : pyqtSignal(ChessVoteResult)
    disconnect : pyqtSignal()
    kill : pyqtSignal(int)
    promote : pyqtSignal(tuple)
    enableCheat : pyqtSignal(bool)
    vote_promote : pyqtSignal()


    def __init__(self):
        super().__init__()

    def stop(self):
        raise NotImplemented
