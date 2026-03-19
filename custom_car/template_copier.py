import datetime
from pathlib import Path
from shutil import copytree
from os.path import exists

class Template:

    def __init__(self, source: Path = '../template', output: Path = '../output'):
        self.source = source
        self.output = output / 'JKU_Car'

    def copy_car_template_to_output(self):
        if exists(self.output):
            date = datetime.datetime.now().strftime("%Y_%m_%d_%H_%M_%S")
            self.output = Path(self.output.__str__() + '_' + date)
        copytree(self.source, self.output)

