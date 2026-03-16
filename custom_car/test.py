from OCC.Core import BRepTools
from OCC.Display.SimpleGui import init_display
from OCC.Core.BRepPrimAPI import BRepPrimAPI_MakeBox
from OCC.Core.TopAbs import TopAbs_VERTEX, TopAbs_EDGE, TopAbs_FACE

display, start_display, add_menu, add_function_to_menu = init_display()

box = BRepPrimAPI_MakeBox(10,10,10).Shape()
display.DisplayShape(box, update=True)

display.SetSelectionMode(TopAbs_VERTEX)

def on_select(shapes):
    pass

display.register_select_callback(on_select)
start_display()