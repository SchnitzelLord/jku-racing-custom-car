import sys
from PyQt5.QtWidgets import QApplication
from custom_car.occ.viewer import Viewer

if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = Viewer()
    window.show()

    sys.exit(app.exec_())
