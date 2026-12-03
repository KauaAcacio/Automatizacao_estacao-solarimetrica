# ==========================================
#              MAIN PROGRAM
# ==========================================

# ====== Part 1: Importing Libraries =======

# Libraries
from file import File
from newData import NewData
from pathlib import Path

import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from imports.returnViews import ReturnViews

# ========== Part 2: Main Program ==========

# Input Of Important Variables
PROGRAM_FOLDER = Path(__file__).resolve().parent
COMPACT_STATION_FILE_PATH = PROGRAM_FOLDER.parent / "simulation" / "simulatedData.txt"

# File opening
compact_station_archive = File(COMPACT_STATION_FILE_PATH)

compact_station_archive.open_file()
compact_station_archive.move_to_last_position()

# Extract the data
data = NewData(compact_station_archive)
data.process_new_data()

# Output of information
output = ReturnViews(data)
output.feedback_on_completion_of_process()

# Closing file
compact_station_archive.store_current_position()
#compact_station_archive.reset_current_position()
compact_station_archive.close_file()