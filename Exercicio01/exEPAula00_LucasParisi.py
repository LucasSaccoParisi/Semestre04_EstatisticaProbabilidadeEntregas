import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import math
import kagglehub
import os

# Base Começo
path = kagglehub.dataset_download("dansbecker/powerlifting-database")

print("Baixado e salvo em:", path)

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

arquivos = os.listdir(path)
print("Arquivos encontrados:", arquivos)

arquivo_csv = [f for f in arquivos if f.endswith(".csv")][1]
caminho_completo = os.path.join(path, arquivo_csv)

df = pd.read_csv(caminho_completo)


print("Tudo ok.")
# Base Fim

# Contando quantidade de colunas & linhas
linhas, colunas = df.shape

print()

print("===NÚMERO DE LINHAS E COLUNAS===")
print("Linhas:", linhas)
print("Colunas:", colunas)

# Verificar quais são as colunas Qualitativas (Nominais/Ordinais) e quais são as Quantitativas (Discretas/Contínuas)

# Total de Colunas: 8
# Colunas:
#   - MeetID - 	Qualitativa Nominal
#   - MeetPath - Qualitativa Nominal
#   - Federation - Qualitativa Nominal
#   - Date - Qualitativa Ordinal, variável temporal
#   - MeetCountry - Qualitativa Nominal
#   - MeetState - Qualitativa Nominal
#   - MeetTown - Qualitativa Nominal
#   - MeetName - Qualitativa Nominal

print()

print("===Colunas Qualitativas e Quantitativas===")


def classificar_coluna(series, id_like_threshold=0.95):
    n = len(series)
    n_unique = series.nunique(dropna=True)
    is_numeric = pd.api.types.is_numeric_dtype(series)

    if is_numeric:
        if n_unique / n > id_like_threshold:
            return "Qualitatica Nominal (númerica mas é identificador)"

        is_integer_like = (
            pd.api.types.is_integer_dtype(series)
            or series.dropna().apply(lambda x: float(x).is_integer()).all
        )
        if is_integer_like:
            return "Quantitativa"
    else:
        return "Qualitativa Nominal"


for col in df.columns:
    resultado = classificar_coluna(df[col])
    print(f"{col}: {resultado}")

# Verificar se há valores ausentes (isnull())
# Como tratá-los: printar --> "Informação NULA em coluna X, linha 123"
print()
print("===Verificando se há alguma variável vazia/nula===")
for lfnsColun in df.columns:
    for lfnsLin in df.index:
        if lfnsLin is None:
            print(f"Informação NULA em coluna {lfnsColun}, linha {lfnsLin}")

print("Parece estar tudo certo...")
print()
print()
# Verificar se há duplicas
print("===Verificando se há variáveis duplicadas===")

detectDupe = df[df.duplicated()]
if detectDupe is True:
    print(f"Informação duplicada --> {detectDupe}")
else:
    print("Não há duplicados")

# Escolha a variável mais importante do seu dataset (sua futura "variável alvo" de ML).
print()
print()
print("====VARIÁVEL MAIS IMPORTANTE ESCOLHIDA====")
varAlvo = df["BodyweightKg"]
print("> A variável vai ser o 'BodyweightKg'")
print(varAlvo)

print()
print()
# Tabela de frequência
print("==Frequência==")

tab_Fab = df.columns.value_counts().sort_index()
tab_Fre = df.columns.value_counts(normalize=True).sort_index()

tab = pd.DataFrame(
    {
        "Frequência Absoluta": tab_Fab,
        "Frequência Relativa": tab_Fre,
    }
)

# Relativa em %
tab["Frequência Relativa (%)"] = (tab["Frequência Relativa"] * 100).round(2)

# Acumulada (absoluta)
tab["Freq. Acumulada"] = tab["Frequência Absoluta"].cumsum()

# Acumulada no Relativa com %
tab["Freq. Relativa Acumulada (%)"] = tab["Frequência Relativa (%)"].cumsum()

print(tab)

print()
print()
