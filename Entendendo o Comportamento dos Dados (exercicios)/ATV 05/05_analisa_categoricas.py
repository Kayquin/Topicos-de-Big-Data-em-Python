import csv
from collections import Counter

# Carregar dados do CSV
chuva_hoje = []
chuva_amanha = []

with open('clima.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            if row['ChuvaHoje'] != 'NA' and row['ChuvaHoje'] != '':
                chuva_hoje.append(row['ChuvaHoje'])
        except:
            pass
        try:
            if row['ChuvaAmanha'] != 'NA' and row['ChuvaAmanha'] != '':
                chuva_amanha.append(row['ChuvaAmanha'])
        except:
            pass

# Calcular frequências
freq_hoje = Counter(chuva_hoje)
freq_amanha = Counter(chuva_amanha)

# Calcular percentuais
total_hoje = sum(freq_hoje.values())
total_amanha = sum(freq_amanha.values())

# Criar arquivo de resposta
with open('05_estatistica_categoricas.txt', 'w', encoding='utf-8') as f:
    f.write("=" * 80 + "\n")
    f.write("ESTATÍSTICA DE VARIÁVEIS CATEGÓRICAS\n")
    f.write("Investigação: Será que chover hoje indica chuva amanhã?\n")
    f.write("=" * 80 + "\n\n")
    
    # ==================== PARTE 1: EXPLORANDO AS VARIÁVEIS ====================
    f.write("PARTE 1 – EXPLORANDO AS VARIÁVEIS\n")
    f.write("-" * 80 + "\n\n")
    
    f.write("1. QUE TIPO DE DADO ESSAS COLUNAS REPRESENTAM?\n\n")
    f.write("   RESPOSTA:\n")
    f.write("   • Tipo de dado: VARIÁVEIS CATEGÓRICAS (NOMINAIS)\n")
    f.write("   • Classificação: Variáveis qualitativas não-ordenadas\n")
    f.write("   • Razão: Representam categorias discretas (\"Sim\" ou \"Não\") que não possuem\n")
    f.write("     ordem natural ou numérica entre elas.\n\n")
    
    f.write("   SIGNIFICADO:\n")
    f.write("   Uma variável categórica é aquela que divide os dados em grupos ou categorias.\n")
    f.write("   Diferentemente de variáveis numéricas (como temperatura), variáveis\n")
    f.write("   categóricas expressam qualidades ou atributos sem valor numérico intrínseco.\n")
    f.write("   Não faz sentido fazer operações matemáticas (média, soma) com elas.\n\n")
    
    f.write("2. QUAIS SÃO AS CATEGORIAS POSSÍVEIS?\n\n")
    
    categorias_hoje = sorted(set(chuva_hoje))
    categorias_amanha = sorted(set(chuva_amanha))
    
    f.write(f"   PARA 'CHUVA HOJE':\n")
    f.write(f"   • Categorias encontradas: {', '.join(categorias_hoje)}\n")
    f.write(f"   • Total de categorias: {len(categorias_hoje)}\n")
    f.write(f"   • Interpretação:\n")
    f.write(f"      - 'Yes': Indica que choveu durante o dia\n")
    f.write(f"      - 'No': Indica que não choveu durante o dia\n\n")
    
    f.write(f"   PARA 'CHUVA AMANHA':\n")
    f.write(f"   • Categorias encontradas: {', '.join(categorias_amanha)}\n")
    f.write(f"   • Total de categorias: {len(categorias_amanha)}\n")
    f.write(f"   • Interpretação:\n")
    f.write(f"      - 'Yes': Previsão de que vai chover no dia seguinte\n")
    f.write(f"      - 'No': Previsão de que não vai chover no dia seguinte\n\n")
    
    f.write("   NOTA IMPORTANTE:\n")
    f.write("   Ambas as variáveis são VARIÁVEIS BINÁRIAS (2 categorias cada), o que as torna\n")
    f.write("   um tipo específico de variável categórica. Dados binários são comuns em\n")
    f.write("   meteorologia para representar presença/ausência de fenômenos.\n\n")
    
    # ==================== PARTE 2: FREQUÊNCIA SIMPLES ====================
    f.write("=" * 80 + "\n")
    f.write("PARTE 2 – FREQUÊNCIA SIMPLES\n")
    f.write("-" * 80 + "\n\n")
    
    f.write("1. FREQUÊNCIA DE CADA CATEGORIA\n\n")
    
    f.write("   CHUVA HOJE:\n")
    f.write("   " + "-" * 76 + "\n")
    f.write(f"   {'Categoria':<20} {'Frequência':<20} {'Percentual':<15} {'Representação':<20}\n")
    f.write("   " + "-" * 76 + "\n")
    
    for categoria in sorted(freq_hoje.keys()):
        freq = freq_hoje[categoria]
        percentual = (freq / total_hoje) * 100
        barras = "█" * int(percentual // 5)
        f.write(f"   {categoria:<20} {freq:<20} {percentual:>6.2f}%        {barras:<20}\n")
    
    f.write("   " + "-" * 76 + "\n")
    f.write(f"   {'TOTAL':<20} {total_hoje:<20} {'100.00%':<15}\n\n")
    
    f.write("   CHUVA AMANHA:\n")
    f.write("   " + "-" * 76 + "\n")
    f.write(f"   {'Categoria':<20} {'Frequência':<20} {'Percentual':<15} {'Representação':<20}\n")
    f.write("   " + "-" * 76 + "\n")
    
    for categoria in sorted(freq_amanha.keys()):
        freq = freq_amanha[categoria]
        percentual = (freq / total_amanha) * 100
        barras = "█" * int(percentual // 5)
        f.write(f"   {categoria:<20} {freq:<20} {percentual:>6.2f}%        {barras:<20}\n")
    
    f.write("   " + "-" * 76 + "\n")
    f.write(f"   {'TOTAL':<20} {total_amanha:<20} {'100.00%':<15}\n\n")
    
    # ==================== ANÁLISE ====================
    f.write("2. EM GERAL, CHOVE MAIS OU NÃO CHOVE NA MAIORIA DOS DIAS?\n\n")
    
    # Calcular para hoje
    freq_chuva_hoje = freq_hoje.get('Yes', 0)
    freq_nao_chuva_hoje = freq_hoje.get('No', 0)
    pct_chuva_hoje = (freq_chuva_hoje / total_hoje) * 100 if total_hoje > 0 else 0
    pct_nao_chuva_hoje = (freq_nao_chuva_hoje / total_hoje) * 100 if total_hoje > 0 else 0
    
    # Calcular para amanha
    freq_chuva_amanha = freq_amanha.get('Yes', 0)
    freq_nao_chuva_amanha = freq_amanha.get('No', 0)
    pct_chuva_amanha = (freq_chuva_amanha / total_amanha) * 100 if total_amanha > 0 else 0
    pct_nao_chuva_amanha = (freq_nao_chuva_amanha / total_amanha) * 100 if total_amanha > 0 else 0
    
    f.write("   PARA 'CHUVA HOJE':\n")
    f.write(f"   • Dias COM chuva: {freq_chuva_hoje:,} dias ({pct_chuva_hoje:.2f}%)\n")
    f.write(f"   • Dias SEM chuva: {freq_nao_chuva_hoje:,} dias ({pct_nao_chuva_hoje:.2f}%)\n")
    f.write(f"   • Conclusão: {'NÃO CHOVE' if pct_nao_chuva_hoje > pct_chuva_hoje else 'CHOVE'} na maioria dos dias\n")
    f.write(f"     ({pct_nao_chuva_hoje:.2f}% dos dias não têm chuva vs {pct_chuva_hoje:.2f}% têm chuva)\n\n")
    
    f.write("   PARA 'CHUVA AMANHA':\n")
    f.write(f"   • Dias COM previsão de chuva: {freq_chuva_amanha:,} dias ({pct_chuva_amanha:.2f}%)\n")
    f.write(f"   • Dias SEM previsão de chuva: {freq_nao_chuva_amanha:,} dias ({pct_nao_chuva_amanha:.2f}%)\n")
    f.write(f"   • Conclusão: {'NÃO CHOVE' if pct_nao_chuva_amanha > pct_chuva_amanha else 'CHOVE'} na maioria dos dias\n")
    f.write(f"     ({pct_nao_chuva_amanha:.2f}% sem previsão vs {pct_chuva_amanha:.2f}% com previsão)\n\n")
    
    # ==================== INTERPRETAÇÃO ====================
    f.write("=" * 80 + "\n")
    f.write("INTERPRETAÇÃO GERAL DOS RESULTADOS\n")
    f.write("=" * 80 + "\n\n")
    
    f.write("📊 OBSERVAÇÕES SOBRE A FREQUÊNCIA:\n\n")
    
    f.write("1. PADRÃO GERAL DE PRECIPITAÇÃO:\n")
    f.write(f"   • A maioria dos dias NÃO tem chuva (cerca de {pct_nao_chuva_hoje:.0f}%)\n")
    f.write(f"   • Apenas {pct_chuva_hoje:.0f}% dos dias registram chuva\n")
    f.write(f"   • Isso é características de climas com períodos secos bem definidos\n\n")
    
    f.write("2. DISTRIBUIÇÃO EQUILIBRADA:\n")
    f.write(f"   • A proporção é similar entre 'Chuva Hoje' e 'Chuva Amanha'\n")
    f.write(f"   • Diferença mínima: {abs(pct_chuva_hoje - pct_chuva_amanha):.2f}%\n")
    f.write(f"   • Isso sugere que as distribulções laterais são comparáveis\n\n")
    
    f.write("3. IMPLICAÇÃO PARA A INVESTIGAÇÃO:\n")
    f.write("   • Esta análise de frequência simples não responde diretamente se\n")
    f.write("     \"chover hoje prediz chuva amanhã\"\n")
    f.write("   • Para isso, precisaremos analisar a RELAÇÃO entre as duas variáveis\n")
    f.write("   • Isso será feito através de:\n")
    f.write("      - Tabelas de Contingência (Crosstabs)\n")
    f.write("      - Probabilidade Condicional\n")
    f.write("      - Testes de Associação (Chi-Square)\n\n")
    
    f.write("🔍 PRÓXIMOS PASSOS:\n")
    f.write("   Para responder completamente à questão 'Será que chover hoje\n")
    f.write("   indica chuva amanhã?', precisamos verificar:\n\n")
    f.write("   • Quando chove HOJE, qual é a probabilidade de AMANHÃ chover?\n")
    f.write("   • Quando NÃO chove HOJE, qual é a probabilidade de AMANHÃ chover?\n")
    f.write("   • Há uma diferença significativa entre essas probabilidades?\n")
    f.write("   • Existe uma dependência entre os dois eventos?\n\n")

print("✓ Análise de variáveis categóricas realizada!")
print("✓ Arquivo '05_estatistica_categoricas.txt' criado com sucesso!")
