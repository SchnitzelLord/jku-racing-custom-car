import csv

class TyreData:
    width: float
    radius: float


def parse_tyre_data(reader: csv.DictReader, cur_tyre_idx: int) -> TyreData:
    data = TyreData()
    for row in reader:
        if cur_tyre_idx > 0:
            pass
        match row[0]:
            case 'name':
                pass #help idk how to do this


def write_tyre_data():
    pass