# ====== Part 1: Importing Libraries =======

# Libraries
import sys
from pathlib import Path

from imports.file import File
from imports.newData import NewData

# ========== Part 2: Main Program ==========

def collect_estacao_compacta(new_data):

    # Input Of Important Variables
    TYPE = "EC"
    
    PROGRAM_FOLDER = Path(__file__).resolve().parent
    COMPACT_STATION_FILE_PATH = PROGRAM_FOLDER.parent.parent / "archive" / "estacao-compacta.txt"

    # File opening
    compact_station_archive = File(COMPACT_STATION_FILE_PATH, TYPE)

    compact_station_archive.open_file()
    compact_station_archive.move_to_last_position()

    # Extract the data

    new_data.process_new_data(TYPE, compact_station_archive)

    # Closing file
    compact_station_archive.store_current_position()
    #compact_station_archive.reset_current_position()
    compact_station_archive.close_file()