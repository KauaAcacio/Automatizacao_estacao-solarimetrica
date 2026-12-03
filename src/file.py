from pathlib import Path
import sys

PROGRAM_FOLDER = Path(__file__).resolve().parent
LAST_READ_POSITION_FOLDER = PROGRAM_FOLDER.parent / "imports" / "history"
sys.path.append(str(LAST_READ_POSITION_FOLDER)) # Adds the folder to the Python search path

import lastReadPosition

class File:

    # Constructor method
    def __init__(self, file_path):
        self.file_path = file_path
        self.file_pointer = None

    def open_file(self):
        file_pointer = open(self.file_path, "r", encoding="utf-8")
        self.file_pointer = file_pointer

    def close_file(self):
        if self.file_pointer is not None:
            self.file_pointer.close()
            self.file_pointer = None

    def read_line(self):
        line = self.file_pointer.readline()
        return line

    def move_to_last_position(self):
        last_position = lastReadPosition.find_last_read_position()
        self.file_pointer.seek(last_position)

    def store_current_position(self):
        current_position = self.file_pointer.tell()
        lastReadPosition.uptade_position(current_position)

    def reset_current_position(self):
        lastReadPosition.uptade_position(0)