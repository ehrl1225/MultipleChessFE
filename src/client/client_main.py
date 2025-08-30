from PyQt6.QtWidgets import QApplication
import sys
from src.widget.client_main_widget import ClientMainWidget
from src.client.client import Client


if __name__ == '__main__':
    app = QApplication(sys.argv)
    client = Client()
    wg = ClientMainWidget(client)
    sys.exit(app.exec())
