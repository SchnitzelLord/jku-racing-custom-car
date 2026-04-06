from pathlib import Path


class Writer:
    """
    A Writer that writes the given data into the corresponding .ini file.
    """
    def __init__(self, path: Path):
        """
        Creates a new Writer object that writes to the file in the given path.

        :param path: The path pointing to the file to be written to.
        """
        self.path = path
        self.temp_lines: list[str] = []

    def load(self):
        """
        Loads the file to be written to into the writer as a list of strings.
        """
        try:
            with open(self.path, 'r') as file:
                self.temp_lines = file.readlines()
        except FileNotFoundError:
            print("File does not exist")

    def save(self):
        """
        Writes the lines that have been saved in the writer's internal list.
        """
        with open(self.path, 'w') as file:
            file.writelines(self.temp_lines)

    def set_value(self, section: str, key: str, value):
        """
        Searches for the specified section and key in that section. If it is found, the value is replaced.

        :param section: Section to look for in the file.
        :param key: Key to look for in the specified section.
        :param value: Value that should be inserted for the specified section and key.
        """
        cur_sec = None
        for i, line in enumerate(self.temp_lines):
            if line.startswith('[') and line.endswith('\n'):
                cur_sec = line[1:-2]
            if cur_sec == section and line.startswith(key + '='):
                self.temp_lines[i] = f"{key}={value}\n"
                return

    def set_multiple_values(self, section: str, keys: list[str], values: list):
        for i in range(len(keys)):
            self.set_value(section, keys[i], values[i])

    # Inserts string after the end of the specified section
    def insert_after_section(self, section: str, input_str: str):
        """
        Inserts the specified string after the last line of the given section.

        :param section: The section to insert after.
        :param input_str: The string to be inserted.
        """
        cur_sec = None
        for i, line in enumerate(self.temp_lines):
            if line.startswith('[') and line.endswith('\n'):
                cur_sec = line[1:-2]
            if cur_sec == section and line == '\n':
                self.temp_lines.insert(i + 1, input_str)
                return

    def append_at_end(self, input_str: str):
        """
        Appends the string at the end of the file.

        :param input_str: String to be appended.
        """
        self.temp_lines.append(input_str)
