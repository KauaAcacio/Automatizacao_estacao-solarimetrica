import sys
from threading import Thread
from pathlib import Path

path_to_folder = Path(__file__).resolve().parent / "estacao-solarimetrica"
sys.path.append(str(path_to_folder))

from estacaoCompactaSimulation import estacao_compacta
from piranometroSimulation import piranometro

# Total Seconds
total_seconds = int(sys.argv[1])

# Time Interval
time_interval = int(sys.argv[2])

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