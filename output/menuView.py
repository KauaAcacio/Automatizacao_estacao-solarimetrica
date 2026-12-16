class MenuView:

    @staticmethod

    def header():
        print("\n==================================================\n",
              "              PAINEL DE CONTROLE",
              "\n==================================================")

    def menu():
        print("\nGERENCIAMENTO DA ESTAÇÃO SOLARIMÉTRICA\n")
        
        print("  [0] Encerrar execução")
        print("  [1] Simular os dados da estação")
        print("  [2] Coletar os dados novos da estação")
        
        print("\n" + "-" * 48 + "\n")

    def showMenu():
        MenuView.header()
        MenuView.menu()

    def simulation():
        print("\n" + "-" * 48)
        print("\nCONFIGURAÇÃO DA SIMULAÇÃO\n")

    def startSimulation():
        print("\n" + "-" * 48)
        print("\nSimulação Iniciada!")

    def simulationInProgress():
        print("\n" + "-" * 48)
        print("\nExiste uma simulação em andamento!")
        
