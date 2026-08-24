# Instale caso necessário (descomente a linha abaixo)
# !pip install pandas matplotlib seaborn scipy kagglehub

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from scipy import stats
import os
import kagglehub


# Estilo padrão para todos plots
plt.rcParams.update(
    {
        "figure.figsize": (10, 5),
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.labelsize": 12,
        "axes.titlesize": 14,
        "font.family": "DejaVu Sans",
    }
)

TEAL = "#0D9488"
AMBER = "#F59E0B"
PURPLE = "#8B5CF6"
BLUE = "#3B82F6"
RED = "#EF4444"
GRAY = "#94A3B8"
DARK = "#0F172A"

path = kagglehub.dataset_download("dansbecker/powerlifting-database")

arquivos = os.listdir(path)
print("Arquivos encontrados:", arquivos)

arquivo_csv = [f for f in arquivos if f.endswith(".csv")][1]
caminho_completo = os.path.join(path, arquivo_csv)

df = pd.read_csv(caminho_completo)
print("Usando Arquivo: ", arquivo_csv)

print()
print("Tudo ok.\n\n")

# Base End -- Código abaixo

# Passo 01: Três variáveis numéricas; suas médias, medianas & modas e comparação

# Três variaveis Númericas
idade = df["Age"]
peso = df["BodyweightKg"]
melhorSquats = df["BestSquatKg"]

# print("=== As Três Variáveis Escolhidas Para o Passo 01===")
# print("Age, \nBodyweightKg, \nBestSquatKg \n\n>> Valores:")
# print(idade, peso, melhorSquats)

# Média, mediana e moda de Age
mediaIdade = idade.mean()
medianaIdade = idade.median()
modaIdade = idade.mode()

mediaMedianaDifIdade = mediaIdade - medianaIdade

# Média, mediana e moda de BodyweightKg
mediaPeso = peso.mean()
medianaPeso = peso.median()
modaPeso = peso.mode()

mediaMedianaDifPeso = mediaPeso - medianaPeso

# Média, mediana e moda de BestSquatKg
mediaSquats = melhorSquats.mean()
medianaSquats = melhorSquats.median()
modaSquats = melhorSquats.mode()

mediaMedianaDifSquats = mediaSquats - medianaSquats

# Mostrar Resultados

tabPasso01 = pd.DataFrame(
    {
        # Idade
        "===Média de Idade===": mediaIdade,
        "===Mediana de Idade===": medianaIdade,
        "===Moda de Idade===": modaIdade,
        # Peso
        "==Media de Peso==": mediaPeso,
        "==Mediana de Peso==": medianaPeso,
        "==Moda de Peso==": modaPeso,
        # Squats
        "=Media de Squats=": mediaSquats,
        "=Mediana de Squats=": medianaSquats,
        "=Moda de Squats=": modaSquats,
    }
)

print(tabPasso01)

print(
    f"\nDiferenças entre Média e Mediana: \n>> Idade = {round(mediaMedianaDifIdade, 0)} \n>> Peso = {round(mediaMedianaDifPeso, 0)} \n>> Squats = {round(mediaMedianaDifSquats, 0)}"
)

# Passo 2:
# Para cada variável
# Calcular Desvio Padrão (`std()`), IQR (`quantile(0.75) - quantile(0.25)`) e Coeficiente de Variação (`std/mean * 100`)

# Idade
stdIdade = idade.std()
iqrIdade = idade.quantile(0.75) - idade.quantile(0.25)
coVarIdade = (idade.std() / idade.mean()) * 100

# Peso
stdPeso = peso.std()
iqrPeso = peso.quantile(0.75) - peso.quantile(0.25)
coVarPeso = (peso.std() / peso.mean()) * 100

# Squats
stdSquats = melhorSquats.std()
iqrSquats = melhorSquats.quantile(0.75) - melhorSquats.quantile(0.25)
coVarSquats = (melhorSquats.std() / melhorSquats.mean()) * 100

# Assimetria
skewIdade = round(idade.skew())
skewPeso = round(peso.skew())
skewSquats = round(melhorSquats.skew())

# Note: Skew de Idade > 0 -- Skew de Peso > 0 -- Skew de Squats = 0

print(
    f"""

    ===Desvio Padrão, IQR, Coeficiente de Variação e Assimetria=== 
    > Desvio:
    >> Idade: {stdIdade}
    >> Peso: {stdPeso}
    >> Squats: {stdSquats}

    > IQR
    >> Idade: {iqrIdade}
    >> Peso: {iqrPeso}
    >> Squats: {iqrSquats}

    > Coeficiente de Variação:
    >> Idade: {coVarIdade}
    >> Peso: {coVarPeso}
    >> Squats:{coVarSquats}
    
    > Assimetria:
    >> Idade: {skewIdade}
    >> Peso: {skewPeso}
    >> Squats: {skewSquats}

    """
)

dc01 = {"Idade": idade, "Peso": peso}
dfc01 = pd.DataFrame(dc01)
coeficiente01 = dfc01.corr()

dc02 = {"Peso02": peso, "Squats": melhorSquats}
dfc02 = pd.DataFrame(dc02)
coeficiente02 = dfc02.corr()
print(
    f"""<< COEFICIENTE entre 2 pares das variáveis numéricas >>
===========================================================
    
    --> Resultado do par 01: 
    {coeficiente01}

    
    --> Resultado do par 02: 
    {coeficiente02}
    """
)
