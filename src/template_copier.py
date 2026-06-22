import os
import shutil
from pathlib import Path
from shutil import copytree
from os.path import exists

class Template:
    """
    This class is responsible for taking the predefined car template and copying it into the output directory.
    """

    def __init__(self, source: Path = Path('../template'), output: Path = Path('../output')):
        """
        Creates a new Template object that copies everything from the given input to the given output directory. If none are given, the default locations are used.

        :param source: The directory where the template files are located.
        :param output: The directory where the car folder should be copied to.
        """
        self.source = source
        self.output = output / 'Mercury'

    def copy_car_template_to_output(self):
        """
        Creates a folder in the output directory of the template object and copies every file from the input directory there.
        If a folder called "JKU_Car" already exists, a new one with the current timestamp will be created and used.
        """
        if exists(self.output):
            shutil.rmtree(self.output)
        copytree(self.source, self.output)

