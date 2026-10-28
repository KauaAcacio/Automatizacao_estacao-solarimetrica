# ==========================================
#              MAIN PROGRAM
# ==========================================

# ====== Part 1: Importing Libraries =======

from import fileManipulation.file import File
from pathlib import Path

# ========== Part 2: Main Program ==========

# Input Of Important Variables

PROGRAM_FOLDER = Path(__file__).resolve().parent

COMPACT_STATION_FILE_PATH = PROGRAM_FOLDER.parent / "simulation" / "simulatedData.txt"

# Number Of Checks
while True:
    try:
        NUMBER_OF_CHECKS = int(input("Enter the number of program checks: "))
        break
    except:
        continue

# Waiting Time
while True:
    try:
        WAITING_TIME = int(input("Enter the waiting time: "))
        break
    except:
        continue

# Start Checks
for specific_verification_number in range(NUMBER_OF_CHECKS):

    # File Opening

    compact_station_archive = File(COMPACT_STATION_FILE_PATH)

    compact_station_archive.open_file()

    line = compact_station_archive.read_line()

    print(line)

    compact_station_archive.close_file()