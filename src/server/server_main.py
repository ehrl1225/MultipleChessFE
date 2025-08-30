from PyQt6.QtWidgets import QApplication
import sys
from src.server.server import Server
from src.widget.server_main_widget import ServerMainWidget

if __name__ == '__main__':
    app = QApplication(sys.argv)
    server = Server()
    server.initServer()
    wg = ServerMainWidget(server)
    sys.exit(app.exec())