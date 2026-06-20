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
        suspension_tracker = QListWidgetItem("Select Suspension (0/2)")
        list_widget.addItem(suspension_tracker)
        track_tracker = QListWidgetItem("Select Track")
        list_widget.addItem(track_tracker)
        wing_tracker = QListWidgetItem("Select Wings (0/3)")
        list_widget.addItem(wing_tracker)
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

    def set_suspension(self, side: SuspState, finished: bool):
        """
        Sets the progress of selecting the suspension parts.

        :param side: Which side has been selected
        :param finished: If it has been selected or reset
        """
        self.susp_progress[side.value] = finished
        nr_of_finished = 0
        for susp in self.susp_progress:
            if susp:
                nr_of_finished += 1
        susp_item = self.list.item(1)
        if susp_item is not None:
            susp_item.setText(f"Select Suspension ({nr_of_finished}/2)")
            if nr_of_finished == 2:
                susp_item.setBackground(QColor(0, 255, 0))
            elif nr_of_finished != 0:
                susp_item.setBackground(QColor(255, 255, 0))
            else:
                susp_item.setBackground(QColor(255, 255, 255))

    def set_track(self, finished: bool):
        """
        Sets the progress of selecting the track.

        :param finished: If it has been selected or not
        """
        track_item = self.list.item(2)
        if finished:
            track_item.setBackground(QColor(0, 255, 0))
        else:
            track_item.setBackground(QColor(255, 255, 255))

    def set_wing(self, side: WingState, finished: bool):
        """
        Sets the progress of selecting the wings.

        :param side: Which wing has been selected
        :param finished: If it has been selected or reset
        """
        self.wing_progress[side.value] = finished
        nr_of_finished = 0
        for wing in self.wing_progress:
            if wing:
                nr_of_finished += 1
        wing_item = self.list.item(3)
        if wing_item is not None:
            wing_item.setText(f"Select Wings ({nr_of_finished}/3)")
            if nr_of_finished == 3:
                wing_item.setBackground(QColor(0, 255, 0))
            elif nr_of_finished != 0:
                wing_item.setBackground(QColor(255, 255, 0))
            else:
                wing_item.setBackground(QColor(255, 255, 255))

    def set_export(self, finished: bool):
        """
        Sets the progress of the export.

        :param finished: If it has been exported or reset
        """
        export_item = self.list.item(4)
        if finished:
            export_item.setBackground(QColor(0, 255, 0))
        else:
            export_item.setBackground(QColor(255, 255, 255))

    def reset(self):
        """
        Resets the progress of everything besides the import.
        """
        self.set_suspension(SuspState.FRONT, False)
        self.set_suspension(SuspState.REAR, False)
        self.set_track(False)
        self.set_wing(WingState.FRONT, False)
        self.set_wing(WingState.BODY, False)
        self.set_wing(WingState.REAR, False)
        self.set_export(False)
