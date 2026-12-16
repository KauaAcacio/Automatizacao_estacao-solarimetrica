import sys
from pathlib import Path

from output.menuView import MenuView

class DataInput:

    @staticmethod

    def confirmation():
        while True:
            try:
                confirmation = str(input("Está certo de sua escolha? (S/N): "))
                if confirmation.upper() == "S":
                    return True
                elif confirmation.upper() == "N":
                    return False
                else:
                    print("Insira uma opção válida\n")
                    continue
            except:
                print("Insira uma opção válida\n")
                continue

    def numberInputMenu():
        list_number = range(3)

        while True:
            try: 
                choose = int(input("Escolha uma opção: "))
                if choose in list_number:
                    return choose
                else:
                    print("Insira uma opção válida\n")
                    continue
            except:
                print("Insira uma opção válida\n")
                continue

    def numberInputCollect():
        list_choice = ["", "0", "1", "2", "3"]

        while True:
            try:
                ask_choice = str(input("Escolha uma opção (ENTER = coletar os dados de todos os equipamentos): "))
                if ask_choice in list_choice:
                    return ask_choice
                else:
                    print("Insira uma opção válida\n")
                    continue
            except:
                print("Insira uma opção válida\n")
                continue

    def numberTimeSimulation():
        while True:
            try:
                total_seconds = int(input("Tempo total de simulação (s): "))
                if total_seconds > 0:
                    return total_seconds
                else: 
                    print("Digite um inteiro positivo\n")
            except:
                print("Digite um inteiro positivo\n")
                continue

    def numberIntervalSimulation():
        while True:
            try:
                time_interval = int(input("Digite o intervalo entre os registros (s): "))
                if time_interval>0:
                    return time_interval
                else:
                    print("Digite um inteiro positivo\n")
            except:
                print("Digite um inteiro positivo\n")
                continue
