from pathlib import Path

PROGRAM_FOLDER = Path(__file__).resolve().parent
LAST_READ_POSITION_FILE_PATH = PROGRAM_FOLDER / "lastReadPosition.txt"

def find_last_read_position():
    with open(LAST_READ_POSITION_FILE_PATH, "r", encoding='utf-8') as file:
        line = file.readline()
        last_position = int(line[29:].strip())
        return last_position

def uptade_position(new_position):
    with open(LAST_READ_POSITION_FILE_PATH, "w", encoding='utf-8') as file:
        new_line = f'Última posição lida em bytes: {new_position}'
        file.write(new_line)