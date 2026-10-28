# ==========================================
#              MAIN PROGRAM
# ==========================================

# ====== Part 1: Importing Libraries =======

# Libraries
from fileManipulation.file import File
from pathlib import Path

# ========== Part 2: Main Program ==========

# Input Of Important Variables
PROGRAM_FOLDER = Path(__file__).resolve().parent

COMPACT_STATION_FILE_PATH = PROGRAM_FOLDER.parent / "simulation" / "simulatedData.txt"

# File Opening
compact_station_archive = File(COMPACT_STATION_FILE_PATH)

compact_station_archive.open_file()

line = compact_station_archive.read_line()

print(line)

compact_station_archive.close_file()