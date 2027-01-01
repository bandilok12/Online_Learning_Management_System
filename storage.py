import json
import os
from pathlib import Path
from lms import LearningManagementSystem
from validation import LMS_Error,Storage_Error

data_file = Path(__file__).resolve().parent/"results.txt"

def save_data(lms,file_path=data_file):
    """Save data as readable JSON text inside a TXT file"""
    file_path = Path(file_path)
    temporary_file = file_path.with_suffix(file_path.suffix + ".tmp")
    try:
        file_path.parent.mkdir(parents=True,exist_ok=True)
        with open(temporary_file,"w",encoding="utf-8") as file:
            json.dump(lms.to_dict(),file,indent=4,ensure_ascii=False)
        os.replace(temporary_file,file_path)
    except OSError as error:
        raise Storage_Error(f"Could not save data: {error}") from error

def load_data(file_path=data_file):
    """Read stored data; start empty only if the file does not exist."""
    try:
        with open(file_path,encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        return LearningManagementSystem("Online Learning Management System")
    except (OSError,UnicodeError,ValueError) as error:
        raise Storage_Error(f"Could not read data: {error}") from error
    try:
        return restore_data(data)
    except (KeyError,TypeError,AttributeError,ValueError,LMS_Error) as error:
        raise Storage_Error(f"Invalid stored data: {error}") from error