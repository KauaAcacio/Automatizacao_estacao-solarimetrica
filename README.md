# Automatizacao_estacao-solarimetrica
Código para coletar os dados provenientes da Estação Solarimétrica

A Estação Solarimétrica é composta por três equipamentos, sendo eles:

- EC - Estação Compacta
- PIR - Piranômetro
- ESP - Espectroradiômetro

## Estação Compacta

A estação compacta é um sistema integrado para monitoramento de variáveis ambientais e meteorológicas. Pode reunir sensores de temperatura, umidade, pressão, vento e radiação, sendo indicada para apoio a ensaios experimentais, estudos solares e acompanhamento das condições climáticas locais.

| Coluna | Significado | Unidade |
| ------ | ----------- | ------ |
| TIMESTAMP | Data e horário da medição | TS |
| RECORD | Número sequencial do registro | RN |
| Temp_Ar | Temperatura do ar | °C |
| Humid_Ar | Umidade relativa do ar | % |
| Ponto_Orvalho_act | Temperatura do ponto de orvalho | °C |
| Press_Ar | Pressão atmosférica | hPa |
| Vento_avg | Velocidade média do vento | m/s |
| Dir_Vento_act | Direção atual do vento | Deg |
| Intens_Chuva | Intensidade da chuva | mm/h |
| Chuva_Diff | Diferença de precipitação registrada | mm |
| Chuva_Diff_Tot | Precipitação total acumulada | mm |

## Piranômetro

Os piranômetros são instrumentos utilizados para medição da irradiância solar global e difusa em uma superfície. São essenciais para caracterização do recurso solar, monitoramento ambiental e avaliação do desempenho de sistemas fotovoltaicos.

| Coluna | Significado | Unidade |
| ------ | ----------- | ------- |
| TIMESTAMP | Data e horário da medição | TS |
| RECORD | Número sequencial do registro | RN |
| GLOB | Irradiância solar global | W/m² |
| DIF | Irradiância solar difusa | W/m² |
| DNI | Irradiância direta normal | W/m² |

## Espectroradiômetro

O espectrorradiômetro é um instrumento utilizado para medir a distribuição espectral da radiação eletromagnética. Em aplicações solares, permite avaliar a irradiância espectral, caracterizar a radiação incidente e estudar a influência da composição espectral no desempenho de materiais, sensores e dispositivos fotovoltaicos.