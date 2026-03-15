import os.path
import random
from OCC.Core.BRep import BRep_Tool
from OCC.Core.Quantity import Quantity_Color, Quantity_TOC_RGB
from OCC.Core.TopAbs import TopAbs_FACE
from custom_car.occ.step_reader import read_step_files
from custom_car.parser import Parser
from custom_car.template_copier import Template
from custom_car.file_management import INPUT_DIR, OUTPUT_DIR
from OCC.Display.SimpleGui import init_display
from custom_car.occ.occ_data import OccData

class Viewer:
    def __init__(self):
        self.display, self.start_display, self.add_menu, self.add_function_to_menu = init_display()
        self.front_sus_data = OccData()
        self.rear_sus_data = OccData()
        self.isActive = False
        self.isFront = True
        self.add_menu("STEP import")
        self.add_menu("Select DWB Suspension Points")
        self.add_menu("Select STRUT Suspension Points")
        self.add_menu("Export")
        self.add_function_to_menu("STEP import", self.import_step)
        self.add_function_to_menu("Select DWB Suspension Points", self.select_front_DWB)
        self.add_function_to_menu("Select DWB Suspension Points", self.select_rear_DWB)
        self.add_function_to_menu("Select DWB Suspension Points", self.save_selection)
        self.add_function_to_menu("Select STRUT Suspension Points", self.select_front_STRUT)
        self.add_function_to_menu("Select STRUT Suspension Points", self.select_rear_STRUT)
        self.add_function_to_menu("Select STRUT Suspension Points", self.save_selection)
        self.add_function_to_menu("Export", self.process_data)
        self.display.GetContext().Activate(TopAbs_FACE)
        self.display.register_select_callback(self.on_select)
        self.start_display()

    def process_data(self):
        template = Template(output=OUTPUT_DIR)
        template.copy_car_template_to_output()
        parser = Parser(INPUT_DIR, OUTPUT_DIR)
        data = parser.parse_car_data()
        data.write_car_data(template.output, self.front_sus_data.set_values(), self.rear_sus_data.set_values())

    def import_step(self):
        files = read_step_files(os.path.join(INPUT_DIR, "step"))
        self.display.EraseAll()
        for file in files:
            #color = Quantity_Color(random.random(), random.random(), random.random(), Quantity_TOC_RGB)
            #self.display.DisplayColoredShape(file, color)
            self.display.DisplayShape(file, update=False)
        self.display.FitAll()
        self.display.Repaint()

    def select_front_DWB(self):
        self.front_sus_data.isDWB = True
        self.isActive = True
        self.isFront = True
        message = "Select Points of front left in this order: Hub Center, Top Front, Top Rear, Bottom Front, \nBottom Rear, Tyre Top, Tyre Bottom, Car Steer, Tyre Steer"


    def select_rear_DWB(self):
        self.rear_sus_data.isDWB = True
        self.isActive = True
        self.isFront = False
        message = "Select Points of rear left in this order: Hub Center, Top Front, Top Rear, Bottom Front, \nBottom Rear, Tyre Top, Tyre Bottom, Car Steer, Tyre Steer"
        print(message)

    def select_front_STRUT(self):
        self.isActive = True
        self.isFront = True

    def select_rear_STRUT(self):
        self.isActive = True
        self.isFront = False

    def save_selection(self):
        self.isActive = False

    def on_select(self, shapes, *kwargs):
        if self.isActive:
            for shape in shapes:
                p = BRep_Tool.Pnt(shape)
                if self.isFront:
                    self.front_sus_data.add_point(p.X(), p.Y(), p.Z())
                else:
                    self.rear_sus_data.add_point(p.X(), p.Y(), p.Z())
        print("Selected")
