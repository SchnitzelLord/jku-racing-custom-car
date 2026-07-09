from PyQt5.QtWidgets import QMainWindow, QListWidget, QListWidgetItem, QWidget, QGridLayout


class InstructionsWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Controls")
        self.resize(1200, 360)
        central = QWidget()
        self.setCentralWidget(central)
        self.layout = QGridLayout(central)
        self.instructions = self.setup_instructions()

    def showEvent(self, event):
        super().showEvent(event)

    def setup_instructions(self) -> QListWidget:
        """
        Sets up the QListWidget for the instructions window and adds one QListWidgetItem per instruction to it.

        :return: QListWidgetItem
        """
        list_widget = QListWidget(self)
        list_widget.setSelectionMode(QListWidget.NoSelection)
        instructions = QListWidgetItem("Selection Help")
        title_font = instructions.font()
        title_font.setPointSize(14)
        title_font.setBold(True)
        text_font = instructions.font()
        text_font.setPointSize(10)
        instructions.setFont(title_font)
        list_widget.addItem(instructions)
        placement_instr = QListWidgetItem("Make sure that the all parts of the object you want to select are visible at the same time.")
        placement_instr.setFont(text_font)
        list_widget.addItem(placement_instr)
        suspension_title = QListWidgetItem("Suspension Selection:")
        suspension_title.setFont(title_font)
        list_widget.addItem(suspension_title)
        suspension_instr = QListWidgetItem("Based on the type of suspension, choose the options in the corresponding menu.")
        suspension_instr.setFont(text_font)
        list_widget.addItem(suspension_instr)
        susp_positioning = QListWidgetItem("Make sure that the tyre and all the rods of the suspension are visible before selecting. For both front and rear, the left-side tyres are used.")
        susp_positioning.setFont(text_font)
        list_widget.addItem(susp_positioning)
        susp_order = QListWidgetItem("The order of selection (Front, Rear) does not matter.")
        susp_order.setFont(text_font)
        list_widget.addItem(susp_order)
        track_title = QListWidgetItem("Track Selection:")
        track_title.setFont(title_font)
        list_widget.addItem(track_title)
        track_instr = QListWidgetItem("Make sure that both wheels on the right are visible at the same time before selecting.")
        track_instr.setFont(text_font)
        list_widget.addItem(track_instr)
        wing_title = QListWidgetItem("Wing Selection:")
        wing_title.setFont(title_font)
        list_widget.addItem(wing_title)
        wing_instr = QListWidgetItem("Make sure that the entire wing is visible at the same time before selecting.")
        wing_instr.setFont(text_font)
        list_widget.addItem(wing_instr)
        wing_order = QListWidgetItem("The order of selection (Front, Body, Rear) does not matter.")
        wing_order.setFont(text_font)
        list_widget.addItem(wing_order)

        self.layout.addWidget(list_widget, 0, 0)
        return list_widget