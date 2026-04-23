import os
import sys
from pathlib import Path

# project root directory
def get_root():
    if getattr(sys, 'frozen', False):
            # Running as EXE
            return Path(os.path.dirname(sys.executable))
    else:
        # Running as script
        return Path(__file__).resolve().parent.parent

def get_resources_dir(relative_path: Path):
    try:
        base_path = Path(sys._MEIPASS)
    except AttributeError:
        base_path = Path(os.path.abspath("."))

    return base_path / relative_path
ROOT_DIR = get_root()

# commonly used folders
INPUT_DIR = ROOT_DIR / "input"
OUTPUT_DIR = ROOT_DIR / "output"
TEMPLATE_DIR = ROOT_DIR / "template"
RESOURCES_DIR = get_resources_dir(ROOT_DIR / "src" / "resources")