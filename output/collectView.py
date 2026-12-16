from imports.newData import NewData

class CollectView:

    @staticmethod

    def showMenuCollect():
        print("\n" + "-" * 48)
        print("\nOPÇÕES DE COLETA\n")
        print("  [1] Coleta da Estação Solarimétrica")
        print("  [2] Coleta do Espectroradiômetro")
        print("  [3] Coleta do Piranômetro")
        print("  [0] Voltar")
        
        print("\n" + "-" * 48 + "\n")

    def collectionStart():
        print("\n" + "-" * 48)
        print("\nColeta Iniciada!!")

    def return_feedback_estacao(newData):
        EC_list_records = newData.get_the_records("EC")

        if not EC_list_records:
            print("\n" + "-" * 48)
            print("\nFEEDBACK DO PROCESSAMENTO DA ESTAÇÃO COMPACTA")
            print("\nNão há dados novos para serem processados!")
            print("Total de registros: 0")

            return None

        numeros_recordacao = ", ".join(map(str, EC_list_records))
        total_registros = len(EC_list_records)

        print("\n" + "-" * 48)
        print("\nFEEDBACK DO PROCESSAMENTO DA ESTAÇÃO COMPACTA")
        print(f"\nTotal de registros processados: {total_registros}")
        print(f"Registros processados: \n\n{numeros_recordacao}")
    
        return None

    def return_feedback_espectroradiometro(newData):
        ESP_list_records = newData.get_the_records("ESP")

        if not ESP_list_records:
            print("\n" + "-" * 48)
            print("\nFEEDBACK DO PROCESSAMENTO DO ESPECTRORADIÔMETRO")
            print("\nNão há dados novos para serem processados!")
            print("Total de registros: 0")
        
            return None
        
        numeros_recordacao = ", ".join(map(str, ESP_list_records))
        total_registros = len(ESP_list_records)
        
        print("\n" + "-" * 48)
        print("\nFEEDBACK DO PROCESSAMENTO DO ESPECTRORADIÔMETRO")
        print(f"\nTotal de registros processados: {total_registros}")
        print(f"Registros processados: \n\n{numeros_recordacao}")
        
        return None

    def return_feedback_piranometro(newData):
        PIR_list_records = newData.get_the_records("PIR")

        if not PIR_list_records:
            print("\n" + "-" * 48)
            print("\nFEEDBACK DO PROCESSAMENTO DO PIRANÔMETRO")
            print("\nNão há dados novos para serem processados!")
            print("Total de registros: 0")
        
            return None
        
        numeros_recordacao = ", ".join(map(str, PIR_list_records))
        total_registros = len(PIR_list_records)
        
        print("\n" + "-" * 48)
        print("\nFEEDBACK DO PROCESSAMENTO DO PIRANÔMETRO")
        print(f"\nTotal de registros processados: {total_registros}")
        print(f"Registros processados: \n\n{numeros_recordacao}")
        
        return None

    def return_all_feedback(newData):
        EC_list_records = newData.get_the_records("EC")
        ESP_list_records = newData.get_the_records("ESP")
        PIR_list_records = newData.get_the_records("PIR")

        print("\n" + "-" * 48)
        print("\nFEEDBACK DO PROCESSAMENTO DE TODOS OS EQUIPAMENTOS")

        # Estação Compacta
        print("\n--- ESTAÇÃO COMPACTA ---")

        if EC_list_records:
            numeros_recordacao = ", ".join(map(str, EC_list_records))
            print(f"\nTotal de registros: {len(EC_list_records)}")
            print(f"Registros processados: \n\n{numeros_recordacao}")
        else:
            print("\nNão há dados novos para serem processados!")
            print("Total de registros: 0")

        # Espectroradiômetro
        print("\n--- ESPECTRORADIÔMETRO ---")

        if ESP_list_records:
            numeros_recordacao = ", ".join(map(str, ESP_list_records))
            print(f"\nTotal de registros: {len(ESP_list_records)}")
            print(f"Registros processados: \n\n{numeros_recordacao}")
        else:
            print("\nNão há dados novos para serem processados!")
            print("Total de registros: 0")

        # Piranômetro
        print("\n--- PIRANÔMETRO ---")
        if PIR_list_records:
            numeros_recordacao = ", ".join(map(str, PIR_list_records))
            print(f"\nTotal de registros: {len(PIR_list_records)}")
            print(f"Registros processados: \n\n{numeros_recordacao}")
        else:
            print("\nNão há dados novos para serem processados!")
            print("Total de registros: 0")

        print("\n" + "-" * 48)

        return None