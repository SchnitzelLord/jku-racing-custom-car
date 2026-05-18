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
    if getattr(sys, 'frozen', False):
        # Running as EXE
        return ROOT_DIR / "_internal" / "resources"
    else:
        # Running as script
        return relative_path / "src" / "resources"

ROOT_DIR = get_root()

# commonly used folders
INPUT_DIR = ROOT_DIR / "input"
OUTPUT_DIR = ROOT_DIR / "output"
TEMPLATE_DIR = ROOT_DIR / "template"
RESOURCES_DIR = get_resources_dir(ROOT_DIR)