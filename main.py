# ==========================================
#              MAIN PROGRAM
# ==========================================

# Libraries
import time
import subprocess
import sys
from pathlib import Path

from output.menuView import MenuView
from service.dataInput import DataInput

project_path = Path(__file__).resolve().parent
simulation_path = project_path / "simulation" / "simulateData.py"

simulation_process = None


# Main Program

while True:

    MenuView.showMenu()

    number = DataInput.numberInputMenu()

    match number:

        case 0:
            break

        case 1:
            if not DataInput.confirmation():
                continue

            if simulation_process is None or simulation_process.poll() is not None:
                MenuView.simulation()
                total_seconds = DataInput.numberTimeSimulation()
                time_interval = DataInput.numberIntervalSimulation()

                simulation_process = subprocess.Popen(
                    [sys.executable, 
                     str(simulation_path),
                     str(total_seconds),
                     str(time_interval)],
                    cwd=simulation_path.parent
                )

                MenuView.startSimulation()

            else:
                MenuView.simulationInProgress()

        case 2:
            print("EXTRAINDO OS DADOS...")

    time.sleep(2)
            