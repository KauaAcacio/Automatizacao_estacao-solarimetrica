# ==========================================
#              MAIN PROGRAM
# ==========================================

# ====== Part 1: Importing Libraries =======

# Libraries
import sys
from pathlib import Path

path_to_folder_file = Path(__file__).resolve().parent.parent / "imports"
sys.path.append(str(path_to_folder_file))
from file import File

path_to_folder_data = Path(__file__).resolve().parent.parent / "data"
sys.path.append(str(path_to_folder_data))
from EC_newData import NewData

path_to_folder_output = Path(__file__).resolve().parent.parent / "output"
sys.path.append(str(path_to_folder_output))
from EC_returnViews import ReturnViews

# ========== Part 2: Main Program ==========

# Input Of Important Variables
PROGRAM_FOLDER = Path(__file__).resolve().parent
COMPACT_STATION_FILE_PATH = PROGRAM_FOLDER.parent / "archive" / "estacao-compacta.txt"

# File opening
compact_station_archive = File(COMPACT_STATION_FILE_PATH, "EC")

compact_station_archive.open_file()
compact_station_archive.move_to_last_position()

# Extract the data
data = NewData(compact_station_archive)
data.process_new_data()

# Output of information
output = ReturnViews(data)
output.return_feedback()

# Closing file
compact_station_archive.store_current_position()
#compact_station_archive.reset_current_position()
compact_station_archive.close_file()