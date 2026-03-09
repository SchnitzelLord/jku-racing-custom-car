import csv

class Wing:
    def __init__(self):
        self.name: str = ''
        self.length: float = 0.0
        self.width: float = 0.0
        self.positon: list[float] = [] # need to read position
        self.starting_angle_degrees: float = 0.0
        self.is_movable: bool = False
        self.combinator_mode: str = ''
        self.max_angle: float = 0.0
        self.min_angle: float = 0.0

def parse_wing_data(filename: str, cur_column: int) -> Wing:
    data = Wing()
    with open(filename) as csvfile:
        reader = csv.reader(csvfile)
        next(reader)
        for row in reader:
            match row[0]:
                case 'name':
                    data.name = row[cur_column]
                case 'length':
                    data.length = float(row[cur_column])
                case 'width':
                    data.width = float(row[cur_column])
                case 'movable':
                    if str(row[cur_column]) == 'True':
                        data.is_movable = True
                case 'starting_angle':
                    data.starting_angle_degrees = float(row[cur_column])
                case 'max_angle':
                    if data.is_movable:
                        data.max_angle = float(row[cur_column])
                case 'min_angle':
                    if data.is_movable:
                        data.min_angle = float(row[cur_column])
                case _:
                    pass
    combinator_mode = 'ADD'
    return data

def write_wing_data(data: Wing, output_path: str):
    pass