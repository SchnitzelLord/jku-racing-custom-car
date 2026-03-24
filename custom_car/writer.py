from pathlib import Path

class Writer:
    def __init__(self, path: Path):
        self.path = path
        self.temp_lines: list[str] = []

    def load(self):
        try:
            with open(self.path, 'r') as file:
                self.temp_lines = file.readlines()
        except FileNotFoundError:
            print("File does not exist")

    def save(self):
        with open(self.path, 'w') as file:
            file.writelines(self.temp_lines)

    # Searches for the value in the specified section and replaces it
    def set_value(self, section: str, key: str, value):
        cur_sec = None
        for i, line in enumerate(self.temp_lines):
            if line.startswith('[') and line.endswith('\n'):
                cur_sec = line[1:-2]
            if cur_sec == section and line.startswith(key + '='):
                self.temp_lines[i] = f"{key}={value}\n"
                return

    def set_multiple_values(self, section: str, keys: list[str] , values: list):
        for i in range(len(keys)):
            self.set_value(section, keys[i], values[i])

    # Inserts string after the end of the specified section
    def insert_after_section(self, section: str, input_str: str):
        cur_sec = None
        for i, line in enumerate(self.temp_lines):
            if line.startswith('[') and line.endswith('\n'):
                cur_sec = line[1:-2]
            if cur_sec == section and line == '\n':
                self.temp_lines.insert(i + 1, input_str)
                return

    def append_at_end(self, input_str: str):
        self.temp_lines.append(input_str)