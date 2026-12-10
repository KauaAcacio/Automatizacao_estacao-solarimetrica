#---------------------BIBLIOTECAS UTILIZADAS---------------------#
import time
from datetime import datetime
import random
import math
from pathlib import Path

#-----------------------FUNÇÕES UTILIZADAS-----------------------#

#Mesmas funções de leitura utilizadas na estação compacta
from estacaoCompactaSimulation import coletar_ultima_linha, dado_especifico

#Cosseno do ângulo zenital do Sol (positivo = dia, negativo ou zero = noite)
def cosseno_zenital(data_hora):
    # CEMTEC/UFMG (Belo Horizonte), com o relógio do computador no horário de Brasília (UTC-3)
    latitude = math.radians(-19.87)
    longitude = -43.96

    dia_do_ano = data_hora.timetuple().tm_yday
    declinacao = math.radians(23.45 * math.sin(math.radians(360 / 365 * (284 + dia_do_ano))))
    b = math.radians(360 / 365 * (dia_do_ano - 81))
    equacao_do_tempo = 9.87 * math.sin(2 * b) - 7.53 * math.cos(b) - 1.5 * math.sin(b) # minutos

    hora = data_hora.hour + data_hora.minute / 60 + data_hora.second / 3600
    hora_solar = hora + (4 * (longitude + 45) + equacao_do_tempo) / 60
    angulo_horario = math.radians(15 * (hora_solar - 12))

    return math.sin(latitude) * math.sin(declinacao) + math.cos(latitude) * math.cos(declinacao) * math.cos(angulo_horario)

def piranometro(quantidade_lacos, intervalo_tempo):

    # Caminho até a piranometro.txt
    path_file_simulated_data = Path(__file__).resolve().parent.parent.parent / "archive" / "piranometro.txt"

    #-------------COLETA DOS DADOS E INSERÇÃO NA SIMULAÇÃO-------------#

    #Record atual antes de iniciar o laço de repetição
    ultima_linha = coletar_ultima_linha(path_file_simulated_data)
    ultimo_record = int(dado_especifico(ultima_linha, 2))

    for i in range(quantidade_lacos):

        #Timestamp
        agora = (datetime.now()).replace(microsecond=0)
        data_e_hora = str(agora)

        #Record
        record = ultimo_record + 1
        ultimo_record = record

        #Altura do Sol no momento da leitura
        cos_zenital = cosseno_zenital(agora)

        #Médias noturnas: leituras do próprio equipamento
        #Desvios e limites noturnos: estações reais BSRN (Payerne) e SURFRAD (Alamosa)
        #Curvas diurnas de céu limpo: ajustadas aos dados de Payerne (junho/2016)

        if cos_zenital > 0:
            #---------------------------DIA---------------------------#

            #DNI
            curva_dni = 949 * cos_zenital ** 0.26
            irradiancia_direta_normal = float(random.gauss(0.99 + curva_dni, max(1.0, 0.002 * curva_dni)))
            irradiancia_direta_normal = max(-4.0, min(irradiancia_direta_normal, 1076.0))

            #DIF
            curva_dif = 116 * cos_zenital ** 0.70
            irradiancia_difusa = float(random.gauss(-2.3 + curva_dif, max(0.17, 0.004 * curva_dif)))
            irradiancia_difusa = max(-4.0, min(irradiancia_difusa, 731.0))

            #GLOB (relação física: global = direta normal x cosseno zenital + difusa)
            irradiancia_global = irradiancia_direta_normal * cos_zenital + irradiancia_difusa
            irradiancia_global = max(-4.0, min(irradiancia_global, 1404.0))

        else:
            #--------------------------NOITE--------------------------#

            #GLOB
            irradiancia_global = float(random.gauss(-3.2, 0.66))
            irradiancia_global = max(-4.0, min(irradiancia_global, 1.0))

            #DIF
            irradiancia_difusa = float(random.gauss(-2.3, 0.17))
            irradiancia_difusa = max(-4.0, min(irradiancia_difusa, 2.0))

            #DNI
            irradiancia_direta_normal = float(random.gauss(0.99, 1.0))
            irradiancia_direta_normal = max(-0.8, min(irradiancia_direta_normal, 4.8))

        irradiancia_global = round(irradiancia_global, 6)
        irradiancia_difusa = round(irradiancia_difusa, 6)
        irradiancia_direta_normal = round(irradiancia_direta_normal, 6)

        #-------------------JUNTAR OS DADOS EM UMA LINHA------------------#

        linha_nova = f'\n"{data_e_hora}",{record},{irradiancia_global},{irradiancia_difusa},{irradiancia_direta_normal}'

        #-------------------ADICIONAR A LINHA NO ARQUIVO------------------#

        file = open(path_file_simulated_data, "a", encoding="UTF-8")
        file.write(linha_nova)
        file.close()

        time.sleep(intervalo_tempo)