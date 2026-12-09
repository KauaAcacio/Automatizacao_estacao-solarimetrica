from pathlib import Path

PROGRAM_FOLDER = Path(__file__).resolve().parent

LAST_READ_POSITION_EC = PROGRAM_FOLDER / "archive" / "EC_lastReadPosition.txt"
LAST_READ_POSITION_ESP = PROGRAM_FOLDER / "archive" / "ESP_lastReadPosition.txt"
LAST_READ_POSITION_PIR = PROGRAM_FOLDER / "archive" / "PIR_lastReadPosition.txt"

def find_last_read_position(type):

    match type:

        case "EC":
            with open(LAST_READ_POSITION_EC, "r", encoding='utf-8') as file:
                next(file)
                line = file.readline()
                last_position = int(line[29:].strip())
                return last_position

        case "ESP":
            with open(LAST_READ_POSITION_ESP, "r", encoding='utf-8') as file:
                next(file)
                line = file.readline()
                last_position = int(line[29:].strip())
                return last_position
            
        case "PIR":
            with open(LAST_READ_POSITION_PIR, "r", encoding='utf-8') as file:
                next(file)
                line = file.readline()
                last_position = int(line[29:].strip())
                return last_position
            
        case _:
            return 0

def uptade_position(new_position, type):

    match type:
    
        case "EC":
            with open(LAST_READ_POSITION_EC, "w", encoding='utf-8') as file:
                first_line = "ESTAÇÃO COMPACTA" + "\n"
                file.write(first_line)
                new_line = f'Última posição lida em bytes: {new_position}'
                file.write(new_line)
    
        case "ESP":
            with open(LAST_READ_POSITION_ESP, "w", encoding='utf-8') as file:
                first_line = "ESPECTRORADIÔMETRO" + "\n"
                file.write(first_line)
                new_line = f'Última posição lida em bytes: {new_position}'
                file.write(new_line)
    
        case "PIR":
            with open(LAST_READ_POSITION_PIR, "w", encoding='utf-8') as file:
                first_line = "PIRANÔMETRO" + "\n"
                file.write(first_line)
                new_line = f'Última posição lida em bytes: {new_position}'
                file.write(new_line)