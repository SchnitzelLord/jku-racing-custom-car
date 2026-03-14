from OCC.Core.TopoDS import TopoDS_Shape
from OCC.Extend.DataExchange import read_step_file
import os
from pathlib import Path

def read_step_files(input_path: str) -> list[TopoDS_Shape]:
    files = []
    for file in os.scandir(input_path):
        if ".stp" in file.name:
            files.append(read_step_file(file.path))
    return files