# ====== Part 1: Importing Libraries =======

# Libraries Used
from threading import Thread
import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

project_solarimetrica = project_root / "src" / "estacao-solarimetrica"
sys.path.insert(0, str(project_solarimetrica))

from imports.newData import NewData
from output.collectView import CollectView

# ========== Part 2: Main Program ==========

# Function Used

from estacaoCompacta import collect_estacao_compacta

# Important Variables

choice_collect = sys.argv[1]
new_data = NewData()

# Ways

match choice_collect:

    case "1":
        compacta_thread = Thread(
            target = collect_estacao_compacta,
            args = (new_data,)
        )

        compacta_thread.start()
        compacta_thread.join()

        CollectView.return_feedback_estacao(new_data)

    case "2":
        print("Funcionalidade ainda não implementada")

        CollectView.return_feedback_espectroradiometro(new_data)

    case "3":
        print("Funcionalidade ainda não implementada")

        CollectView.return_feedback_piranometro(new_data)

    case "":
        threads = [
            Thread(target=collect_estacao_compacta, args=(new_data,)),
            #Thread(target=collect_espectroradiometro, args=(new_data,)),
            #Thread(target=collect_piranometro, args=(new_data,)) 
        ]

        for thread in threads:
            thread.start()

        for thread in threads:
            thread.join()

        CollectView.return_all_feedback(new_data)
