import csv

class Wing:
    name: str
    length: float
    width: float
    positon: tuple
    starting_angle_degrees: float
    is_movable: bool
    combinator_mode: str
    max_angle: float
    min_angle: float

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
                    else:
                        data.is_movable = False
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
