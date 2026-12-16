# ==========================================
#              MAIN PROGRAM
# ==========================================

# Libraries
import time
import subprocess
import sys
from pathlib import Path

from output.menuView import MenuView
from output.simulationView import SimulationView
from service.dataInput import DataInput
from output.collectView import CollectView

project_path = Path(__file__).resolve().parent

simulation_path = project_path / "simulation" / "simulateData.py"
collect_path = project_path / "src" / "collectData.py"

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
                SimulationView.simulationConfig()
                total_seconds = DataInput.numberTimeSimulation()
                time_interval = DataInput.numberIntervalSimulation()

                SimulationView.startSimulation()

                simulation_process = subprocess.Popen(
                    [sys.executable, 
                     str(simulation_path),
                     str(total_seconds),
                     str(time_interval)],
                    cwd=simulation_path.parent
                )

            else:
                SimulationView.simulationInProgress()

        case 2:
            CollectView.showMenuCollect()
            choice_collect = DataInput.numberInputCollect()

            if choice_collect == 0:
                continue

            CollectView.collectionStart()

            collection_process = subprocess.Popen(
                [sys.executable,
                 str(collect_path),
                 str(choice_collect)],
                cwd=collect_path.parent
            )


            
    time.sleep(2)
            