import csv
from collections import Counter
from statistics import median

ARQUIVO_CSV = "clima.csv"
ARQUIVO_SAIDA = "09_investigando_valores_ausentes.txt"

# Colunas pedidas no exercicio (ajustadas aos nomes reais do CSV)
colunas_numericas = [
    "MinTemp", "MaxTemp", "Umidade9", "Umidade15", "Pressao9", "Pressao15"
]
colunas_categoricas = [
    "DirecaoVento", "DirecaoVento9", "DirecaoVento15", "ChuvaHoje", "ChuvaAmanha"
]
colunas_analisadas = colunas_numericas + colunas_categoricas


def eh_nulo(v):
    return v is None or v == "" or v == "NA"


# Leitura do dataset
linhas = []
with open(ARQUIVO_CSV, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        linhas.append(row)

n_total = len(linhas)

# Parte 1 - contagem de nulos por coluna
nulos_por_coluna = {}
for col in colunas_analisadas:
    nulos_por_coluna[col] = sum(1 for r in linhas if eh_nulo(r.get(col)))

# idmax/idmin equivalente
col_mais_ausente = max(nulos_por_coluna, key=nulos_por_coluna.get)
col_menos_ausente = min(nulos_por_coluna, key=nulos_por_coluna.get)

# Parte 2 - comparacoes de nulos em pares

# Umidade9 vs Umidade15
u9_null = [i for i, r in enumerate(linhas) if eh_nulo(r.get("Umidade9"))]
u15_null = [i for i, r in enumerate(linhas) if eh_nulo(r.get("Umidade15"))]
u9_set = set(u9_null)
u15_set = set(u15_null)

u_ambas = len(u9_set & u15_set)
u_somente_9 = len(u9_set - u15_set)
u_somente_15 = len(u15_set - u9_set)

# Pressao9 vs Pressao15
p9_null = [i for i, r in enumerate(linhas) if eh_nulo(r.get("Pressao9"))]
p15_null = [i for i, r in enumerate(linhas) if eh_nulo(r.get("Pressao15"))]
p9_set = set(p9_null)
p15_set = set(p15_null)

p_ambas = len(p9_set & p15_set)
p_somente_9 = len(p9_set - p15_set)
p_somente_15 = len(p15_set - p9_set)

# Parte 2 - MinTemp
min_temp_validos = [float(r["MinTemp"]) for r in linhas if not eh_nulo(r.get("MinTemp"))]
min_temp_mediana = median(min_temp_validos) if min_temp_validos else None
min_temp_nulos = nulos_por_coluna["MinTemp"]

# Parte 3 - Tratamento
# Numericas: mediana | Categoricas: moda

# Moda de DirecaoVento
direcao_validos = [r["DirecaoVento"] for r in linhas if not eh_nulo(r.get("DirecaoVento"))]
moda_direcao = Counter(direcao_validos).most_common(1)[0][0] if direcao_validos else "SEM_MODO"

# Copia tratada em memoria
linhas_tratadas = []
for r in linhas:
    novo = dict(r)

    if eh_nulo(novo.get("MinTemp")):
        novo["MinTemp"] = f"{min_temp_mediana:.1f}" if min_temp_mediana is not None else "0"

    if eh_nulo(novo.get("DirecaoVento")):
        novo["DirecaoVento"] = moda_direcao

    linhas_tratadas.append(novo)

# Validacao apos tratamento
min_temp_nulos_pos = sum(1 for r in linhas_tratadas if eh_nulo(r.get("MinTemp")))
direcao_nulos_pos = sum(1 for r in linhas_tratadas if eh_nulo(r.get("DirecaoVento")))

min_temp_validos_pos = [float(r["MinTemp"]) for r in linhas_tratadas if not eh_nulo(r.get("MinTemp"))]
min_temp_mediana_pos = median(min_temp_validos_pos) if min_temp_validos_pos else None

# Texto interpretativo sobre co-ocorrencia

def interpreta_coocorrencia(ambas, somente_a, somente_b):
    total_env = ambas + somente_a + somente_b
    if total_env == 0:
        return "Nao ha ausencias nesse par de variaveis."
    proporcao_ambas = (ambas / total_env) * 100
    if proporcao_ambas >= 70:
        return "A maior parte dos nulos ocorre nos mesmos registros (co-ocorrencia alta)."
    if proporcao_ambas >= 40:
        return "Ha co-ocorrencia moderada de nulos, mas tambem faltas isoladas."
    return "A co-ocorrencia de nulos e baixa; as faltas ocorrem mais separadamente."

interp_umidade = interpreta_coocorrencia(u_ambas, u_somente_9, u_somente_15)
interp_pressao = interpreta_coocorrencia(p_ambas, p_somente_9, p_somente_15)

# Parte 4 - Confianca no dataset
pct_mais_ausente = (nulos_por_coluna[col_mais_ausente] / n_total) * 100 if n_total > 0 else 0

if pct_mais_ausente > 20:
    parecer_modelo = "Usaria com cautela para ML: sim, mas com pipeline rigoroso de tratamento/validacao."
else:
    parecer_modelo = "Sim, o dataset e utilizavel para ML com tratamento padrao de ausentes."

# Criacao do arquivo final 09
with open(ARQUIVO_SAIDA, "w", encoding="utf-8") as out:
    out.write("=" * 92 + "\n")
    out.write("EXERCICIO 09 - INVESTIGANDO VALORES AUSENTES NO CLIMA\n")
    out.write("=" * 92 + "\n")
    out.write(f"Total de registros analisados: {n_total:,}\n\n")

    out.write("PARTE 1 - DIAGNOSTICO\n")
    out.write("-" * 92 + "\n")
    out.write("1) Quantidade de valores nulos por coluna:\n\n")
    out.write(f"{'Coluna':<20} {'Nulos':>12} {'% Nulos':>12}\n")
    out.write("-" * 46 + "\n")
    for c in colunas_analisadas:
        nulos = nulos_por_coluna[c]
        pct = (nulos / n_total) * 100 if n_total > 0 else 0
        out.write(f"{c:<20} {nulos:>12,} {pct:>11.2f}%\n")

    out.write("\n2) Variavel com mais e menos ausentes (equivalente a idxmax/idxmin):\n")
    out.write(f"- Mais ausentes: {col_mais_ausente} ({nulos_por_coluna[col_mais_ausente]:,})\n")
    out.write(f"- Menos ausentes: {col_menos_ausente} ({nulos_por_coluna[col_menos_ausente]:,})\n\n")

    out.write("Pergunta: Existe variavel que pode comprometer mais a analise? Por que?\n")
    out.write(
        f"- Sim. {col_mais_ausente} e a mais critica porque concentra {pct_mais_ausente:.2f}% de ausencias, "
        "o que pode gerar vies, reduzir amostra valida e afetar modelos/estatisticas se nao for tratada.\n\n"
    )

    out.write("PARTE 2 - ANALISE\n")
    out.write("-" * 92 + "\n")
    out.write("3) Comparacao de ausencias em pares de variaveis:\n\n")

    out.write("Umidade9 vs Umidade15\n")
    out.write(f"- Nulo em ambas: {u_ambas:,}\n")
    out.write(f"- Nulo so em Umidade9: {u_somente_9:,}\n")
    out.write(f"- Nulo so em Umidade15: {u_somente_15:,}\n")
    out.write(f"- Interpretacao: {interp_umidade}\n\n")

    out.write("Pressao9 vs Pressao15\n")
    out.write(f"- Nulo em ambas: {p_ambas:,}\n")
    out.write(f"- Nulo so em Pressao9: {p_somente_9:,}\n")
    out.write(f"- Nulo so em Pressao15: {p_somente_15:,}\n")
    out.write(f"- Interpretacao: {interp_pressao}\n\n")

    out.write("4) Analise da variavel MinTemp:\n")
    out.write(f"- Mediana (antes do tratamento): {min_temp_mediana:.2f}\n")
    out.write(f"- Valores nulos em MinTemp (antes): {min_temp_nulos:,}\n")
    out.write(
        "- A mediana e robusta a outliers e continua representativa mesmo com alguns ausentes, "
        "desde que a proporcao de faltantes nao seja extrema.\n\n"
    )

    out.write("PARTE 3 - TRATAMENTO\n")
    out.write("-" * 92 + "\n")
    out.write("5) Estrategia escolhida:\n")
    out.write("- Numericas: imputacao pela mediana (robusta a valores extremos).\n")
    out.write("- Categoricas: imputacao pela moda (categoria mais frequente).\n\n")

    out.write("6) Aplicacao nas colunas MinTemp e DirecaoVento:\n")
    out.write(f"- MinTemp nulo -> preenchido com mediana ({min_temp_mediana:.2f}).\n")
    out.write(f"- DirecaoVento nulo -> preenchido com moda ({moda_direcao}).\n\n")

    out.write("7) Verificacao apos tratamento:\n")
    out.write(f"- Nulos em MinTemp (depois): {min_temp_nulos_pos:,}\n")
    out.write(f"- Nulos em DirecaoVento (depois): {direcao_nulos_pos:,}\n")
    out.write(f"- Mediana de MinTemp (depois): {min_temp_mediana_pos:.2f}\n")
    out.write(
        "- Resultado: as duas colunas tratadas ficaram sem nulos e a mediana de MinTemp foi preservada.\n\n"
    )

    out.write("PARTE 4 - DESAFIO FINAL\n")
    out.write("-" * 92 + "\n")
    out.write("8) Voce confiaria nesse dataset para treinar ML?\n")
    out.write(f"- {parecer_modelo}\n\n")

    out.write("9) O que ainda preocupa?\n")
    out.write("- Possivel mecanismo nao aleatorio de ausencia (MNAR), que pode introduzir vies.\n")
    out.write("- Necessidade de avaliar sazonalidade e dependencia temporal (serie temporal).\n")
    out.write("- Necessidade de validar impacto da imputacao no desempenho do modelo.\n")
    out.write("- Balanceamento da variavel alvo de chuva para evitar vies de classe.\n")

print("Arquivo 09_investigando_valores_ausentes.txt criado com sucesso.")
