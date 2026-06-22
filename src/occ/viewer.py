import math
import os
import random
from itertools import combinations
from pathlib import Path

import numpy as np
from OCC.Display.backend import load_backend

from src.occ.Table import Table
from src.occ.helper import SelectState, WingState, SuspState
from src.occ.controls_window import ControlsWindow
from src.occ.instructions_window import InstructionsWindow
from src.occ.progress_tracker import ProgressTracker
from src.occ.wing_pos_data import OccWingData

# Needs to be loaded before qtViewer3d can be imported
load_backend("pyqt5")
from PyQt5.QtGui import QIcon, QFont
from OCC.Display.qtDisplay import qtViewer3d
from PyQt5.QtWidgets import QMainWindow, QToolBar, QAction, QLabel, QFileDialog
from OCC.Core.BRep import BRep_Tool
from OCC.Core.Quantity import Quantity_Color, Quantity_TOC_RGB
from OCC.Core.gp import gp_Pnt
from OCC.Extend.TopologyUtils import TopologyExplorer

from src.occ.step_reader import read_step_files
from src.parser import Parser
from src.template_copier import Template
from src.file_management import INPUT_DIR, OUTPUT_DIR, TEMPLATE_DIR, ROOT_DIR, RESOURCES_DIR
from src.occ.occ_data import OccSusData


class Viewer(QMainWindow):
    def __init__(self):
        """
        Initializes the main qt-window and the OCC-Viewer and returns a viewer object.
        """
        super().__init__()

        # Setup data
        self.table = None
        self.controls = None
        self.instructions = None
        self.progress_tracker = None
        self.front_sus_data: OccSusData = OccSusData()
        self.rear_sus_data: OccSusData = OccSusData()
        self.wing_positions: OccWingData = OccWingData()
        # variables that describe the current states of the selection
        self.selection_state = SelectState.NONE
        self.values_set = False

        self.curHub: list[float] = [0, 0, 0]
        self.front_HUB: list[float] = [0, 0, 0]
        self.rear_HUB: list[float] = [0, 0, 0]
        self.wing_origin: list[float] = [0, 0, 0]
        self.input = INPUT_DIR
        self.output = OUTPUT_DIR
        self.message = []
        self.message_idx: int = 0

        # Setup Qt window
        self.setWindowTitle("JKU AC Custom Car")
        self.setWindowIcon(QIcon(os.path.join(RESOURCES_DIR, "icon_alt.ico")))
        self.resize(1280, 720)

        # Setup Viewer
        self.viewer = qtViewer3d(self)
        self.setCentralWidget(self.viewer)
        self.display = self.viewer._display

        self.viewer.InitDriver()
        # Setup Toolbar
        toolbar = QToolBar("Import")  #
        menubar = self.menuBar()
        file_menu = menubar.addMenu("&File")
        dwb_selection_menu = menubar.addMenu("&DWB Selection")
        strut_selection_menu = menubar.addMenu("&STRUT Selection")
        susp_selection_menu = menubar.addMenu("&Suspension Selection")
        wing_selection_menu = menubar.addMenu("&Wing Selection")
        export_menu = menubar.addMenu("&Export")
        help_menu = menubar.addMenu("&Help")
        self.addToolBar(toolbar)

        input_button = QAction("Define Input Values", self)
        input_button.triggered.connect(self.open_table)
        file_menu.addAction(input_button)
        select_input_button = QAction("Select Input Directory", self)
        select_input_button.triggered.connect(self.select_input)
        file_menu.addAction(select_input_button)
        select_output_button = QAction("Select Output Directory", self)
        select_output_button.triggered.connect(self.select_output)
        file_menu.addAction(select_output_button)
        file_menu.addSeparator()
        step_import_button = QAction("Import STEP Files", self)
        step_import_button.triggered.connect(self.import_step)
        file_menu.addAction(step_import_button)

        front_dwb_button = QAction("Select Front DWB", self)
        front_dwb_button.triggered.connect(self.select_front_DWB)
        dwb_selection_menu.addAction(front_dwb_button)
        rear_dwb_button = QAction("Select Rear DWB", self)
        rear_dwb_button.triggered.connect(self.select_rear_DWB)
        dwb_selection_menu.addAction(rear_dwb_button)

        front_strut_button = QAction("Select Front Strut", self)
        front_strut_button.triggered.connect(self.select_front_STRUT)
        strut_selection_menu.addAction(front_strut_button)
        rear_strut_button = QAction("Select Rear DWB", self)
        rear_strut_button.triggered.connect(self.select_rear_STRUT)
        strut_selection_menu.addAction(rear_strut_button)

        track_button = QAction("Get Track Width", self)
        track_button.triggered.connect(self.select_track)
        susp_selection_menu.addAction(track_button)

        front_wing_button = QAction("Select Front Wing", self)
        front_wing_button.triggered.connect(self.select_front_wing)
        wing_selection_menu.addAction(front_wing_button)
        body_wing_button = QAction("Select Body Wing", self)
        body_wing_button.triggered.connect(self.select_body_wing)
        wing_selection_menu.addAction(body_wing_button)
        rear_wing_button = QAction("Select Rear Wing", self)
        rear_wing_button.triggered.connect(self.select_rear_wing)
        wing_selection_menu.addAction(rear_wing_button)

        save_selection_button = QAction("Save (Current) Selection", self)
        save_selection_button.triggered.connect(self.save_selection)
        toolbar.addAction(save_selection_button)
        reset_button = QAction("Reset Selection", self)
        reset_button.triggered.connect(self.reset_data)
        toolbar.addAction(reset_button)
        export_button = QAction("Export as AC Car", self)
        export_button.triggered.connect(self.process_data)
        export_menu.addAction(export_button)

        controls_button = QAction("Controls", self)
        controls_button.triggered.connect(self.open_controls)
        help_menu.addAction(controls_button)
        instructions_button = QAction("Selection Help", self)
        instructions_button.triggered.connect(self.open_instructions)
        help_menu.addAction(instructions_button)

        self.setup_progress_tracker()

        # Setup status bar
        self.status_bar = self.statusBar()
        self.select_message = QLabel("No Selection")
        self.select_message.setFont(QFont("Arial", 14))
        self.status_bar.addPermanentWidget(self.select_message)

        # Setup Selection
        self.display.SetSelectionModeFace()  # Does not do anything since (for some reason) it always stays in shape selection mode

    def showEvent(self, event):
        super().showEvent(event)
        self.viewer.InitDriver()
        self.display.View.MustBeResized()

    # Takes the selected data and csv files and converts them to the AC car
    def process_data(self):
        """
        Copies the template files into the output folder.
        Afterwards it takes the data from the input folder and the points selected in the GUI and replaces the template values.
        """
        template = Template(TEMPLATE_DIR, self.output)
        template.copy_car_template_to_output()
        parser = Parser(self.input, template.output)
        data = parser.parse_car_data()
        if not self.values_set:
            self.front_sus_data.set_values("front")
            self.rear_sus_data.set_values("rear")
            self.wing_positions.set_values(self.wing_origin)
            self.values_set = True
        data.write_car_data(template.output, self.front_sus_data, self.rear_sus_data, self.wing_positions)
        self.progress_tracker.set_export(True)

    def setup_progress_tracker(self):
        """
        Creates the progress tracker window and sets it up for use.
        """
        self.progress_tracker = ProgressTracker()
        self.progress_tracker.show()

    def open_table(self):
        """
        Creates a Table class object used to define the physics input values of the car in the GUI.
        """
        self.table = Table(INPUT_DIR)
        self.table.show()

    def open_controls(self):
        self.controls = ControlsWindow()
        self.controls.show()

    def open_instructions(self):
        self.instructions = InstructionsWindow()
        self.instructions.show()

    def import_step(self):
        """
        Calls read_step_files() from step_reader.py and then displays each shape separately in a randomly selected color.
        """
        loading_widget = QLabel("Loading Files")
        self.status_bar.addWidget(loading_widget)
        files = read_step_files(os.path.join(INPUT_DIR, "step"))
        self.display.EraseAll()
        # Splits each object up into separate shapes to make selection easier
        total_x = 0
        total_y = 0
        total_z = 0
        total = 0
        for file in files:
            t = TopologyExplorer(file)
            total += t.number_of_vertices()
            for vertex in t.vertices():
                vert = BRep_Tool.Pnt(vertex)
                total_x += vert.X()
                total_y += vert.Y()
                total_z += vert.Z()
            for solid in t.solids():
                color = Quantity_Color(random.random(), random.random(), random.random(), Quantity_TOC_RGB)
                self.display.DisplayColoredShape(solid, color)
        self.wing_origin = [total_x / total, total_y / total, total_z / total]
        self.display.FitAll()
        self.display.Repaint()
        self.status_bar.removeWidget(loading_widget)
        self.status_bar.showMessage("Loaded all STEP files", 4000)
        self.progress_tracker.set_import(True)

    def select_front_DWB(self):
        if self.selection_state != SelectState.NONE:
            self.save_selection()
        self.front_sus_data.isDWB = True
        self.selection_state = SelectState.FRONT_HUB
        self.message = ["Please Select Tyre Rubber (Front Left)", "Please Select Top Front Rod (Front Left)",
                        "Please Select Top Rear Rod (Front Left)", "Please Select Bottom Front Rod (Front Left)",
                        "Please Select Bottom Rear Rod (Front Left)", "Please Select Steer Rod (Front Left)",
                        "Please Save Selection"]
        self.select_message.setText(self.message[self.message_idx])
        self.change_label_color(True)
        self.message_idx += 1
        self.display.register_select_callback(self.on_select_susp)

    def select_rear_DWB(self):
        if self.selection_state != SelectState.NONE:
            self.save_selection()
        self.rear_sus_data.isDWB = True
        self.selection_state = SelectState.REAR_HUB
        self.message = ["Please Select Tyre Rubber (Rear Left)", "Please Select Top Front Rod (Rear Left)",
                        "Please Select Top Rear Rod (Rear Left)", "Please Select Bottom Front Rod (Rear Left)",
                        "Please Select Bottom Rear Rod (Rear Left)", "Please Select Steer Rod (Rear Left)",
                        "Please Save Selection"]
        self.select_message.setText(self.message[self.message_idx])
        self.change_label_color(True)
        self.message_idx += 1
        self.display.register_select_callback(self.on_select_susp)

    def select_front_STRUT(self):
        if self.selection_state != SelectState.NONE:
            self.save_selection()
        self.selection_state = SelectState.FRONT_HUB
        self.message = ["Please Select Tyre Rubber (Front Left)", "Please Select Strut Rod (Front Left)",
                        "Please Select Bottom Front Rod (Front Left)", "Please Select Bottom Rear Rod (Front Left)",
                        "Please Select Steer Rod (Front Left)", "Please Save Selection"]
        self.select_message.setText(self.message[self.message_idx])
        self.change_label_color(True)
        self.message_idx += 1
        self.display.register_select_callback(self.on_select_susp)

    def select_rear_STRUT(self):
        if self.selection_state != SelectState.NONE:
            self.save_selection()
        self.selection_state = SelectState.REAR_HUB
        self.message = ["Please Select Tyre Rubber (Rear Left)", "Please Select Strut Rod (Rear Left)",
                        "Please Select Bottom Front Rod (Rear Left)", "Please Select Bottom Rear Rod (Rear Left)",
                        "Please Select Steer Rod (Rear Left)", "Please Save Selection"]
        self.select_message.setText(self.message[self.message_idx])
        self.change_label_color(True)
        self.message_idx += 1
        self.display.register_select_callback(self.on_select_susp)

    def select_track(self):
        if self.selection_state != SelectState.NONE:
            self.save_selection()
        self.selection_state = SelectState.TRACK
        self.message = ["Please Select Tyre Rubber (Front Right)", "Please Select Tyre Rubber (Rear Right)",
                        "Please Save Selection"]
        self.select_message.setText(self.message[self.message_idx])
        self.change_label_color(True)
        self.message_idx += 1
        self.display.register_select_callback(self.on_select_track)

    def select_front_wing(self):
        if self.selection_state != SelectState.NONE:
            self.save_selection()
        self.selection_state = SelectState.FRONT_WING
        self.message = ["Please Select The Front-Most Front Left Wing Blade", "Please Select The Front-Most Front Right Wing Blade", "Please Save Selection"]
        self.select_message.setText(self.message[self.message_idx])
        self.change_label_color(True)
        self.message_idx += 1
        self.display.register_select_callback(self.on_select_wing)

    def select_body_wing(self):
        if self.selection_state != SelectState.NONE:
            self.save_selection()
        self.selection_state = SelectState.BODY_WING
        self.message = ["Please Select The Left Body Wing Blade","Please Select The Right Body Wing Blade", "Please Save Selection"]
        self.select_message.setText(self.message[self.message_idx])
        self.change_label_color(True)
        self.message_idx += 1
        self.display.register_select_callback(self.on_select_wing)

    def select_rear_wing(self):
        if self.selection_state != SelectState.NONE:
            self.save_selection()
        self.selection_state = SelectState.REAR_WING
        self.message = ["Please Select The Front-Most Rear Wing Blade", "Please Save Selection"]
        self.select_message.setText(self.message[self.message_idx])
        self.change_label_color(True)
        self.message_idx += 1
        self.display.register_select_callback(self.on_select_wing)

    def save_selection(self):
        if self.selection_state != SelectState.NONE:
            self.message_idx = 0
            self.select_message.setText("No Selection")
            self.change_label_color(False)
            if self.selection_state == SelectState.FRONT_WING or self.selection_state == SelectState.BODY_WING or self.selection_state == SelectState.REAR_WING:
                match self.selection_state:
                    case SelectState.FRONT_WING:
                        self.progress_tracker.set_wing(WingState.FRONT, True)
                    case SelectState.BODY_WING:
                        self.progress_tracker.set_wing(WingState.BODY, True)
                    case SelectState.REAR_WING:
                        self.progress_tracker.set_wing(WingState.REAR, True)
                self.display.unregister_callback(self.on_select_wing)
            elif self.selection_state == SelectState.TRACK:
                self.progress_tracker.set_track(True)
                self.display.unregister_callback(self.on_select_track)
            else:
                match self.selection_state:
                    case SelectState.FRONT_ROD:
                        self.progress_tracker.set_suspension(SuspState.FRONT, True)
                    case SelectState.REAR_ROD:
                        self.progress_tracker.set_suspension(SuspState.REAR, True)
                self.display.unregister_callback(self.on_select_susp)
            self.selection_state = SelectState.NONE

    def reset_data(self):
        self.front_sus_data = OccSusData()
        self.rear_sus_data = OccSusData()
        self.curHub = [0, 0, 0]
        self.message_idx = 0
        self.select_message.setText("No Selection")
        self.change_label_color(False)
        if self.selection_state != SelectState.NONE:
            if self.selection_state == SelectState.FRONT_WING or self.selection_state == SelectState.BODY_WING or self.selection_state == SelectState.REAR_WING:
                self.display.unregister_callback(self.on_select_wing)
            elif self.selection_state == SelectState.TRACK:
                self.display.unregister_callback(self.on_select_track)
            else:
                self.display.unregister_callback(self.on_select_susp)
        self.selection_state = SelectState.NONE
        self.values_set = False
        self.progress_tracker.reset()


    def on_select_susp(self, shapes, *kwargs):
        """
        If the viewer is in selection mode, the currently selected shape will be processed.
        The shape is turned into a list of vertices and the needed points will be extracted.

        :param shapes: The selected shape as a list of TopoDS_Shape.
        :param kwargs: Arguments passed through selection callback. These are not used.
        """
        if self.selection_state == SelectState.FRONT_HUB or self.selection_state == SelectState.REAR_HUB:
            for shape in shapes:
                t = TopologyExplorer(shape)
                vertices_shapes = t.vertices()
                vertices_coord = []
                for vertex in vertices_shapes:
                    p = BRep_Tool.Pnt(vertex)
                    vertices_coord.append([p.X(), p.Y(), p.Z()])
                center = get_center_point(vertices_coord)
                self.curHub = [center.X(), center.Y(), center.Z()]
                camber = calculate_camber(vertices_coord, self.curHub)
                if self.selection_state == SelectState.FRONT_HUB:
                    self.front_sus_data.add_point(center.X(), center.Y(), center.Z())
                    self.front_HUB = self.curHub.copy()
                    self.front_sus_data.static_camber = camber
                    self.selection_state = SelectState.FRONT_ROD
                else:
                    self.rear_sus_data.add_point(center.X(), center.Y(), center.Z())
                    self.rear_HUB = self.curHub.copy()
                    self.front_sus_data.wheelbase = get_distance(self.front_HUB, self.curHub)
                    self.rear_sus_data.static_camber = camber
                    self.selection_state = SelectState.REAR_ROD
            self.select_message.setText(self.message[self.message_idx])
            self.message_idx += 1
        elif self.selection_state == SelectState.FRONT_ROD or self.selection_state == SelectState.REAR_ROD:
            for shape in shapes:
                t = TopologyExplorer(shape)
                vertices_shapes = t.vertices()
                vertices_coord = []
                for vertex in vertices_shapes:
                    p = BRep_Tool.Pnt(vertex)
                    vertices_coord.append([p.X(), p.Y(), p.Z()])
                points = get_points(vertices_coord, self.curHub)
                if self.selection_state == SelectState.FRONT_ROD:
                    self.front_sus_data.add_point(points[0][0], points[0][1], points[0][2])
                    self.front_sus_data.add_point(points[1][0], points[1][1], points[1][2])
                else:
                    self.rear_sus_data.add_point(points[0][0], points[0][1], points[0][2])
                    self.rear_sus_data.add_point(points[1][0], points[1][1], points[1][2])
                    if self.rear_sus_data.isDWB and self.message_idx == 6:
                        self.rear_sus_data.toe_out = get_length(vertices_coord)
                    elif self.message_idx == 5:
                        self.rear_sus_data.toe_out = get_length(vertices_coord)
            self.select_message.setText(self.message[self.message_idx])
            self.message_idx += 1

    def on_select_track(self, shapes, *kwargs):
        for shape in shapes:
            t = TopologyExplorer(shape)
            vertices_shapes = t.vertices()
            vertices_coord = []
            for vertex in vertices_shapes:
                p = BRep_Tool.Pnt(vertex)
                vertices_coord.append([p.X(), p.Y(), p.Z()])
            center = get_center_point(vertices_coord)
            if self.message_idx == 1:
                distance = get_distance([center.X(), center.Y(), center.Z()], self.front_HUB)
                self.front_sus_data.track_width = distance
            elif self.message_idx == 2:
                distance = get_distance([center.X(), center.Y(), center.Z()], self.rear_HUB)
                self.rear_sus_data.track_width = distance
        self.select_message.setText(self.message[self.message_idx])
        self.message_idx += 1

    def on_select_wing(self, shapes, *kwargs):
        """
        If the viewer is in selection mode, the currently selected shape will be processed.
        The shape is turned into a list of vertices and the needed points will be extracted.

        :param shapes: The selected shape as a list of TopoDS_Shape.
        :param kwargs: Arguments passed through selection callback. These are not used.
        """
        for shape in shapes:
            t = TopologyExplorer(shape)
            vertices_shapes = t.vertices()
            vertices_coord = []
            for vertex in vertices_shapes:
                p = BRep_Tool.Pnt(vertex)
                vertices_coord.append([p.X(), p.Y(), p.Z()])
            center = get_center_point(vertices_coord)
            self.wing_positions.point_list.append([center.X(), center.Y(), center.Z()])
            """if self.selection_state == SelectState.FRONT_WING:
                self.wing_positions.front_wing.append(center.X())
                self.wing_positions.front_wing.append(center.Y())
                self.wing_positions.front_wing.append(center.Z())
            elif self.selection_state == SelectState.BODY_WING:
                self.wing_positions.body_wing.append(center.X())
                self.wing_positions.body_wing.append(center.Y())
                self.wing_positions.body_wing.append(center.Z())
            elif self.selection_state == SelectState.REAR_WING:
                self.wing_positions.rear_wing.append(center.X())
                self.wing_positions.rear_wing.append(center.Y())
                self.wing_positions.rear_wing.append(center.Z())"""
            self.select_message.setText(self.message[self.message_idx])
            self.message_idx += 1

    def select_input(self):
        """
        Opens a dialog window where the user can select an input directory. Overwrites the standard input path.
        """
        dialog = QFileDialog(self)
        dialog.setFileMode(QFileDialog.Directory)
        if dialog.exec_():
            file_names = dialog.selectedFiles()
            self.input = Path(file_names[0])

    def select_output(self):
        """
        Opens a dialog window where the user can select an output directory. Overwrites the standard output path.
        """
        dialog = QFileDialog(self)
        dialog.setFileMode(QFileDialog.Directory)
        if dialog.exec_():
            file_names = dialog.selectedFiles()
            self.output = Path(file_names[0])

    def change_label_color(self, selecting: bool):
        if selecting:
            self.select_message.setStyleSheet("background-color: rgb(255, 255, 0);")
        else:
            self.select_message.setStyleSheet("background-color: rgb(255, 255, 255);")


def get_points(vertices: list[list[float]], hub_point: list[float]) -> list[list[float]]:
    """
    Calculates the needed connection points for the suspension based off the selected shape in the GUI.
    It takes the closest and farthest points as the two attachment points and divides their coordinates by 1000 to go from *mm* to *m*.

    :param vertices: The selected shape represented as a list of vertices. Each vertex is again a list of coordinates.
    :param hub_point: The wheel hub center point which is used as reference.
    :return: A list of the closest and farthest vertices in relation to the hub point, that will be used for the suspension. The first element is the closest and the second element is the farthest.
    """
    min_point: list[float] = []
    min_distance: float = 1000000000
    max_point: list[float] = []
    max_distance: float = 0
    for vertex in vertices:
        cur_vector = [vertex[0] - hub_point[0], vertex[1] - hub_point[1], vertex[2] - hub_point[2]]
        cur_distance = math.sqrt(
            math.pow(cur_vector[0], 2) + math.pow(cur_vector[1], 2) + math.pow(cur_vector[2], 2))
        if cur_distance < min_distance:
            min_distance = cur_distance
            min_point = list(vertex)
        if cur_distance > max_distance:
            max_distance = cur_distance
            max_point = list(vertex)
    min_point[0] = min_point[0] / 1000  # needs to be inverted, since ac expects x to be in the opposite direction
    min_point[1] = min_point[1] / 1000
    min_point[2] = min_point[2] / 1000
    max_point[0] = max_point[0] / 1000
    max_point[1] = max_point[1] / 1000
    max_point[2] = max_point[2] / 1000
    point_list = [min_point, max_point]
    return point_list


def get_center_point(vertices: list[list[float]]) -> gp_Pnt:
    """
    Calculates the center point of the selected shape in the GUI.
    For ease of use and implementation, it averages out the the x, y and z coordinates of all vertices of the shape.

    :param vertices: The selected shape represented as a list of vertices. Each vertex is again a list of coordinates.
    :return: The center point of the given shape.
    """
    total_x = 0
    total_y = 0
    total_z = 0
    length = len(vertices)
    for vertex in vertices:
        total_x += vertex[0]
        total_y += vertex[1]
        total_z += vertex[2]
    return gp_Pnt(total_x / length, total_y / length, total_z / length)


def get_distance(point1: list[float], point2: list[float]) -> float:
    """
    Calculates the distance between two points.

    :param point1: The first point
    :param point2: The second point
    :return: The absolute distance between the two points.
    """
    distance = math.sqrt(
        math.pow(point1[0] - point2[0], 2) + math.pow(point1[1] - point2[1], 2) + math.pow(point1[2] - point2[2], 2))
    return round(distance / 1000, 2)


def get_length(vertices: list[list[float]]) -> float:
    """
    Gets the length of a shape by calculating the maximum distance between two points.

    :param vertices: The shape represented as a list of vertices. Each vertex is again a list of coordinates.
    :return: The length of the given shape.
    """
    max_dist = -1
    for a, b in combinations(vertices, 2):
        dist = math.dist(a, b)
        if dist > max_dist:
            max_dist = dist
    return round(max_dist / 1000, 2)


def calculate_camber(vertices: list[list[float]], center: list[float]) -> float: #bad
    """
    Calculates the static camber of a wheel based on its vertices.

    :param vertices: The wheel given as a list of vertices. Each vertex is again a list of coordinates.
    :param center: The center point of the wheel.
    :return: The static camber of the wheel in relation to the y-axis, given in degrees.
    """
    for vertex in vertices:
        vertex[0] -= center[0]
        vertex[1] -= center[1]
        vertex[2] -= center[2]
    vertex_array = np.array(vertices)
    convolution = np.cov(vertex_array.T)
    eigenvalues, eigenvectors = np.linalg.eigh(convolution)
    wheel_axis = eigenvectors[:, np.argmax(eigenvalues)]
    if wheel_axis[1] < 0:
        wheel_axis = -wheel_axis
    degrees = math.acos((wheel_axis[1]) / math.sqrt(
        math.pow(wheel_axis[0], 2) + math.pow(wheel_axis[1], 2) + math.pow(wheel_axis[2], 2)))
    degrees = -math.degrees(degrees)
    return round(degrees, 2)