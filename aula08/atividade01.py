# Análise sobre a evolução dos registros de estelionato no Estado do Rio de Janeiro ao longo do tempo
# É necessário compreender como a quantidade de ocorrências de estelionato se comporta mês a mês,
# identificando se existe um padrão de distribuição desses registros ao longo dos períodos analisados.
# Também é necessário identificar os meses e anos com maiores e menores concentração de registros de estelionato

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# Conectando os dados
try:
    print('Obtendo dados...')

    END_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    # possíveis tipos de caracteres
    # 'utf-8', 'iso-8859-1', latin1, cp1252

    # Colocando o arquivo csv do site num Data Frame
    df_crimes = pd.read_csv(END_DADOS, sep=';', encoding='iso-8859-1')
    print(df_crimes)

    # Delimitando variáveis
    df_estelionato = df_crimes[['ano','mes_ano','estelionato']]
    # print(df_estelionato.head())
    os.system('cls')

    # agrupando e quantificando
    df_estelionato = df_estelionato.groupby(['mes_ano']).sum(['estelionato'])
    print(df_estelionato.head(12))



except Exception as e:
    print(f'Erro ao obter dados {e}')

try:
    print('\nObter informações do padrão de roubos de veículos')

    array_estelionato = np.array(df_estelionato['estelionato'])

    # medidas de tendência central
    media = np.mean(array_estelionato)
    mediana = np.median(array_estelionato)
    dist_media_mediana = ((media - mediana) / mediana) * 100

    print(50*'-')
    print(f'\nDados de Medida Central')
    print(f'Média: {media:.2f}')
    print(f'Mediana: {mediana:.2f}')
    print(f'Distância entre média e mediana: {dist_media_mediana:.2f}')



except Exception as e:
    print(f'erro ao obter informações {e}')

# Obtendo medidas estatísticas
