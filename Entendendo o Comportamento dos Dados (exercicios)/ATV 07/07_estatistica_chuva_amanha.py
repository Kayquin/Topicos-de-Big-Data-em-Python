import csv
from collections import Counter

# Leitura da coluna categórica ChuvaAmanha
valores = []

with open("clima.csv", "r", encoding="utf-8") as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        valor = linha.get("ChuvaAmanha", "")
        if valor and valor != "NA":
            valores.append(valor)

frequencias = Counter(valores)
total = sum(frequencias.values())
qtd_yes = frequencias.get("Yes", 0)
qtd_no = frequencias.get("No", 0)

categoria_mais_comum = frequencias.most_common(1)[0][0] if total > 0 else "Sem dados"
percentual_yes = (qtd_yes / total) * 100 if total > 0 else 0
percentual_no = (qtd_no / total) * 100 if total > 0 else 0

# Grafico de barras em texto
escala = 50  # largura maxima da barra
barra_yes = "#" * round((qtd_yes / total) * escala) if total > 0 else ""
barra_no = "#" * round((qtd_no / total) * escala) if total > 0 else ""

with open("07_estatistica_chuva_amanha.txt", "w", encoding="utf-8") as saida:
    saida.write("=" * 80 + "\n")
    saida.write("ESTATISTICA DE CATEGORICAS - EXERCICIO 07\n")
    saida.write("Variavel analisada: ChuvaAmanha\n")
    saida.write("=" * 80 + "\n\n")

    saida.write("1. EM QUANTOS DIAS CHOVEU NO DIA SEGUINTE?\n")
    saida.write(f"   Resposta: {qtd_yes:,} dias com categoria 'Yes'.\n\n")

    saida.write("2. QUAL CATEGORIA E MAIS COMUM?\n")
    saida.write(f"   Resposta: '{categoria_mais_comum}' e a categoria mais frequente.\n")
    saida.write(f"   Frequencias -> No: {qtd_no:,} | Yes: {qtd_yes:,}\n\n")

    saida.write("3. APROXIMADAMENTE QUAL PERCENTUAL DOS DIAS TEM CHUVA NO DIA SEGUINTE?\n")
    saida.write(f"   Resposta: {percentual_yes:.2f}% dos dias tem chuva no dia seguinte.\n")
    saida.write(f"   (Sem chuva: {percentual_no:.2f}%)\n\n")

    saida.write("4. GRAFICO DE BARRAS (ASCII)\n")
    saida.write("   Escala: 50 blocos = 100%\n\n")
    saida.write(f"   No  | {barra_no:<50} | {percentual_no:6.2f}% ({qtd_no:,})\n")
    saida.write(f"   Yes | {barra_yes:<50} | {percentual_yes:6.2f}% ({qtd_yes:,})\n\n")

    saida.write("INTERPRETACAO\n")
    saida.write("- A classe 'No' domina a distribuicao, indicando que a maior parte dos dias\n")
    saida.write("  nao apresenta chuva no dia seguinte.\n")
    saida.write("- A classe 'Yes' representa uma minoria, em torno de um quinto dos registros.\n")

print("Arquivo 07_estatistica_chuva_amanha.txt criado com sucesso.")
