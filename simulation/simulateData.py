import sys
from threading import Thread
from pathlib import Path

path_to_folder = Path(__file__).resolve().parent / "estacao-solarimetrica"
sys.path.append(str(path_to_folder))

from estacaoCompactaSimulation import estacao_compacta
from piranometroSimulation import piranometro

# Total Seconds
while True:
    try:
        total_seconds = int(input("Digite a quantidade de segundos que o programa funcionará (s): "))
        break
    except:
        continue

# Time Interval
while True:
    try:   
        time_interval = int(input("Digite a quantidade de segundos de espera para cada repetição (s): "))
        break
    except:
        continue

number_of_loops = round(total_seconds/time_interval)

# Equipments (all of them run at the same time)
equipments = [estacao_compacta, piranometro]

threads = [Thread(target=equipment, args=(number_of_loops, time_interval), daemon=True) for equipment in equipments]

for thread in threads:
    thread.start()

# Waiting in 1 second steps keeps Ctrl+C working
for thread in threads:
    while thread.is_alive():
        thread.join(1)