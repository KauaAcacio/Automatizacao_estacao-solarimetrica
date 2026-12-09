import sys
from pathlib import Path

path_to_folder = Path(__file__).resolve().parent / "estacao-solarimetrica"
sys.path.append(str(path_to_folder))

from estacaoCompactaSimulation import estacao_compacta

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

estacao_compacta(number_of_loops, time_interval)