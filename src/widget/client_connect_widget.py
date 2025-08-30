from PyQt6.QtWidgets import QWidget, QRadioButton, QPushButton, QHBoxLayout, QVBoxLayout, QLineEdit, QLabel, QMessageBox

from src.abstract_classes.abstract_client_connect_widget import AbstractClientConnectWidget
from src.abstract_classes.abstract_client_main_widget import AbstractClientMainWidget


class ClientConnectWidget(AbstractClientConnectWidget):
    def __init__(self, super_widget):
        super().__init__()
        self.super_widget:AbstractClientMainWidget = super_widget
        self.client = super_widget.client
        self.worker = super_widget.worker
        self.initUI()

    def initUI(self) -> None:
        self.white_btn = QRadioButton('white')
        self.black_btn = QRadioButton('black')
        self.viewer_btn = QRadioButton('관전')
        self.nickname_lb = QLabel("닉네임")
        self.nickname_le = QLineEdit()
        self.radio_btns = [self.white_btn, self.black_btn, self.viewer_btn]
        self.connect_btn = QPushButton('Connect')

        self.setUI()

        radio_hbox = QHBoxLayout()
        radio_hbox.addWidget(self.white_btn)
        radio_hbox.addWidget(self.black_btn)
        radio_hbox.addWidget(self.viewer_btn)

        nickname_hbox = QHBoxLayout()
        nickname_hbox.addWidget(self.nickname_lb)
        nickname_hbox.addWidget(self.nickname_le)

        main_vbox = QVBoxLayout()
        main_vbox.addLayout(radio_hbox)
        main_vbox.addLayout(nickname_hbox)
        main_vbox.addWidget(self.connect_btn)

        self.setLayout(main_vbox)

    def setUI(self) -> None:
        self.viewer_btn.setChecked(True)
        self.connect_btn.clicked.connect(self.connect)
        self.nickname_le.returnPressed.connect(self.connect)
        self.worker.connect.connect(self.connect2)

    def connect(self) -> None:
        if (self.nickname_le.text() == ""):
            return
        if self.nickname_le.text().lower() == "server":
            QMessageBox.warning(self, '경고', '부적절한 닉네임 입니다.')
            return
        retval = self.super_widget.client.initClient()
        if (retval == -2):
            QMessageBox.warning(self, '경고', '서버가 열리지 않았습니다.')
            return
        self.client.setNickname(self.nickname_le.text())
        return

    def connect2(self) -> None:
        if self.white_btn.isChecked():
            self.client.setWhite()

        elif self.black_btn.isChecked():
            self.client.setBlack()
        elif self.viewer_btn.isChecked():
            self.client.setViewer()
        self.super_widget.chess_widget.setChessColor()
        self.changeWidget()


    def getCheckedRadio(self) -> int:
        for rb_index, rb in enumerate(self.radio_btns):
            if rb.isChecked():
                return rb_index

    def changeWidget(self):
        self.super_widget.changeWidget("chess")
