import json  # JSON read/write standard module.
import os  # Files and folders create/manage cheyyadaniki.
from pathlib import Path  # OS-independent file path construction.


DATA_DIR = Path(__file__).resolve().parent / "data"  # Script location daggara data folder path; terminal location meeda depend kaadu.


def load_json(filename):  # Given JSON file ni read chese function.
    path = DATA_DIR / filename  # Actual file path prepare chestham.
    try:  # File read error ravachu kabatti try.
        with path.open("r", encoding="utf-8") as file:  # Read mode; with block file automatic ga close chestundi.
            data = json.load(file)  # JSON content ni Python object ga decode chestham.
        if not isinstance(data, list):  # Ee project data files top-level lists ga undali.
            raise ValueError(f"{filename} must contain a list")  # Wrong file structure ni report chestham.
        return data  # Loaded list return chestham.
    except FileNotFoundError:  # First run lo file lekapothe catch chestham.
        return []  # Empty records list tho start chestham.
    except json.JSONDecodeError as error:  # Invalid JSON format error catch chestham.
        raise ValueError(f"Invalid JSON in {filename}; fix the file before continuing") from error  # Corrupt data silently overwrite cheyyakunda stop chestham.


def save_json(filename, data):  # List ni JSON file lo save chese function.
    os.makedirs(DATA_DIR, exist_ok=True)  # Data folder missing ayithe create chestham.
    path = DATA_DIR / filename  # Destination file path.
    temp_path = path.with_suffix(".tmp")  # First temporary file lo write chestham.
    with temp_path.open("w", encoding="utf-8") as file:  # Temporary file write mode lo open chestham.
        json.dump(data, file, indent=4)  # Python list/dictionary ni readable JSON ga convert chesi save chestham.
    os.replace(temp_path, path)  # Successful write tarvatha original file ni replace chestham.
