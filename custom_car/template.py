import datetime
from shutil import copytree
from os.path import exists

class Template:
    source: str
    output: str

    def __init__(self, source: str = '../template', output: str = '../output/JKU_Car'):
        self.source = source
        self.output = output


    def copy_car_template_to_output(self):
        if exists(self.output):
            self.output += datetime.datetime.now().strftime("%Y_%m_%d_%H_%M_%S")
        copytree(self.source, self.output)

