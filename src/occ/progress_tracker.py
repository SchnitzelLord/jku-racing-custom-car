from PyQt5.QtGui import QColor
from PyQt5.QtWidgets import QMainWindow, QListWidget, QListWidgetItem, QWidget, QGridLayout, QDesktopWidget

from src.occ.helper import WingState, SuspState, SelectState


class ProgressTracker(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Progress Tracker")
        self.resize(320, 360)
        central = QWidget()
        self.setCentralWidget(central)
        self.layout = QGridLayout(central)

        self.list = self.setup_list()
        self.wing_progress: list[bool] = [False, False, False]
        self.susp_progress: list[bool] = [False, False]
        self.move_window()

    def showEvent(self, event):
        super().showEvent(event)

    def setup_list(self) -> QListWidget:
        """
        Sets up the a QListWidget for the progress tracker with one QListWidgetItem per task.

        :return: QListWidget
        """
        list_widget = QListWidget(self)
        import_tracker = QListWidgetItem("Import STEP files")
        list_widget.addItem(import_tracker)
        suspension_front_tracker = QListWidgetItem("Select Front Suspension")
        list_widget.addItem(suspension_front_tracker)
        suspension_rear_tracker = QListWidgetItem("Select Rear Suspension")
        list_widget.addItem(suspension_rear_tracker)
        track_tracker = QListWidgetItem("Select Track")
        list_widget.addItem(track_tracker)
        wing_front_tracker = QListWidgetItem("Select Front Wing")
        list_widget.addItem(wing_front_tracker)
        wing_body_tracker = QListWidgetItem("Select Body Wing")
        list_widget.addItem(wing_body_tracker)
        wing_rear_tracker = QListWidgetItem("Select Rear Wing")
        list_widget.addItem(wing_rear_tracker)
        export_tracker = QListWidgetItem("Export car")
        list_widget.addItem(export_tracker)
        self.layout.addWidget(list_widget, 0, 0)
        return list_widget

    def move_window(self):
        """
        Moves the window such that it is in the bottom-right corner of the screen
        """

        ag = QDesktopWidget().availableGeometry()
        sg = QDesktopWidget().screenGeometry()

        widget = self.geometry()
        x = ag.width() - widget.width()
        y = 2 * ag.height() - sg.height() - widget.height()
        self.move(x, y)

    def set_import(self, finished: bool):
        """
        Sets the progress of the import.

        :param finished: If the files have been imported or not
        """
        import_item = self.list.item(0)
        if finished:
            import_item.setBackground(QColor(0, 255, 0))
        else:
            import_item.setBackground(QColor(255, 255, 255))

    def set_front_suspension(self, finished: bool):
        """
        Sets the progress of selecting the front suspension.

        :param finished: If it has been selected or not
        """
        suspension_item = self.list.item(1)
        if finished:
            suspension_item.setBackground(QColor(0, 255, 0))
        else:
            suspension_item.setBackground(QColor(255, 255, 255))

    def set_rear_suspension(self, finished: bool):
        """
        Sets the progress of selecting the rear suspension.

        :param finished: If it has been selected or not
        """
        suspension_item = self.list.item(2)
        if finished:
            suspension_item.setBackground(QColor(0, 255, 0))
        else:
            suspension_item.setBackground(QColor(255, 255, 255))

    def set_track(self, finished: bool):
        """
        Sets the progress of selecting the track.

        :param finished: If it has been selected or not
        """
        track_item = self.list.item(3)
        if finished:
            track_item.setBackground(QColor(0, 255, 0))
        else:
            track_item.setBackground(QColor(255, 255, 255))

    def set_front_wing(self, finished: bool):
        """
        Sets the progress of selecting the front wing.

        :param finished: If it has been selected or not
        """
        wing_item = self.list.item(4)
        if finished:
            wing_item.setBackground(QColor(0, 255, 0))
        else:
            wing_item.setBackground(QColor(255, 255, 255))

    def set_body_wing(self, finished: bool):
        """
        Sets the progress of selecting the body wing.

        :param finished: If it has been selected or not
        """
        wing_item = self.list.item(5)
        if finished:
            wing_item.setBackground(QColor(0, 255, 0))
        else:
            wing_item.setBackground(QColor(255, 255, 255))

    def set_rear_wing(self, finished: bool):
        """
        Sets the progress of selecting the rear wing.

        :param finished: If it has been selected or not
        """
        wing_item = self.list.item(6)
        if finished:
            wing_item.setBackground(QColor(0, 255, 0))
        else:
            wing_item.setBackground(QColor(255, 255, 255))

    def set_export(self, finished: bool):
        """
        Sets the progress of the export.

        :param finished: If it has been exported or reset
        """
        export_item = self.list.item(7)
        if finished:
            export_item.setBackground(QColor(0, 255, 0))
        else:
            export_item.setBackground(QColor(255, 255, 255))

    def reset(self):
        """
        Resets the progress of everything besides the import.
        """
        self.set_front_suspension(False)
        self.set_rear_suspension(False)
        self.set_track(False)
        self.set_front_wing(False)
        self.set_body_wing(False)
        self.set_rear_wing(False)
        self.set_export(False)
