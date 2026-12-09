from EC_newData import NewData
import sys
from pathlib import Path

caminho_src = Path(__file__).resolve().parent.parent / "src"

sys.path.append(str(caminho_src))

class ReturnViews:

    def __init__(self, newData):
        self.newData = newData

    def return_feedback(self):
        list_of_records = self.newData.get_the_records()
        separador = "=" * 48

        if not list_of_records:
            print (
                f"{separador}\n"
                "          FEEDBACK DO PROCESSAMENTO\n"
                f"{separador}\n\n"
                "Não há dados novos para serem processados.\n\n"
                "Total de registros processados: 0\n"
                f"{separador}" + "\n"
            ) 

            return None

        numeros_recordacao = ", ".join(map(str, list_of_records))
        total_registros = len(list_of_records)

        print (
            f"{separador}\n"
            "          FEEDBACK DO PROCESSAMENTO\n"
            f"{separador}\n\n"
            f"Total de registros processados: {total_registros}\n\n"
            "Registros processados:\n"
            f"{numeros_recordacao}\n\n"
            f"{separador}" + "\n"
        )

        return None