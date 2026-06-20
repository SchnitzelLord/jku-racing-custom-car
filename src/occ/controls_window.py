from PyQt5.QtWidgets import QMainWindow, QListWidget, QListWidgetItem, QWidget, QGridLayout, QAbstractItemView


class ControlsWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Controls")
        self.resize(1200, 360)
        central = QWidget()
        self.setCentralWidget(central)
        self.layout = QGridLayout(central)
        self.controls = self.setup_controls()

    def showEvent(self, event):
        super().showEvent(event)

    def setup_controls(self) -> QListWidget:
        """
        Sets up the QListWidget for the controls window and adds one QListWidgetItem per line to it.

        :return:
        """
        list_widget = QListWidget(self)
        list_widget.setSelectionMode(QListWidget.NoSelection)
        select_controls = QListWidgetItem("Left-Click: Select")
        text_font = select_controls.font()
        text_font.setPointSize(10)
        select_controls.setFont(text_font)
        list_widget.addItem(select_controls)
        rotate_controls = QListWidgetItem("Hold Left-Click: Rotate")
        rotate_controls.setFont(text_font)
        list_widget.addItem(rotate_controls)
        move_controls = QListWidgetItem("Hold Middle Mouse Button: Move")
        move_controls.setFont(text_font)
        list_widget.addItem(move_controls)
        zoom_controls = QListWidgetItem("Scroll Wheel: Zoom")#
        zoom_controls.setFont(text_font)
        list_widget.addItem(zoom_controls)
        hint_widget = QListWidgetItem("Caution: If you click into empty space while in selection mode, it will select a random point in space")
        hint_widget.setFont(text_font)
        list_widget.addItem(hint_widget)
        self.layout.addWidget(list_widget, 0, 0)
        return list_widget