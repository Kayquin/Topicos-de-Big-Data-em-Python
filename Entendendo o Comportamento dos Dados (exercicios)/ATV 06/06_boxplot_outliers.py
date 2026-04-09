import csv

# Carregar dados do CSV
dados_chuva = {'Yes': [], 'No': []}

with open('clima.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            if (row['Umidade9'] != 'NA' and row['Umidade9'] != '' and 
                row['ChuvaHoje'] != 'NA' and row['ChuvaHoje'] != ''):
                umidade = float(row['Umidade9'])
                chuva = row['ChuvaHoje']
                if chuva in dados_chuva:
                    dados_chuva[chuva].append(umidade)
        except:
            pass

# Função para calcular percentis
def percentil(dados, p):
    sorted_data = sorted(dados)
    k = (len(sorted_data) - 1) * p / 100
    f = int(k)
    c = k - f
    if f + 1 < len(sorted_data):
        return sorted_data[f] * (1 - c) + sorted_data[f + 1] * c
    else:
        return sorted_data[f]

# Função para calcular estatísticas
def calcular_boxplot(dados, categoria):
    sorted_data = sorted(dados)
    n = len(dados)
    
    q1 = percentil(dados, 25)
    q2 = percentil(dados, 50)  # mediana
    q3 = percentil(dados, 75)
    iqr = q3 - q1
    
    whisker_sup = q3 + 1.5 * iqr
    whisker_inf = q1 - 1.5 * iqr
    
    # Identificar outliers
    outliers_acima = [x for x in dados if x > whisker_sup]
    outliers_abaixo = [x for x in dados if x < whisker_inf]
    
    media_outliers_acima = sum(outliers_acima) / len(outliers_acima) if outliers_acima else 0
    media_outliers_abaixo = sum(outliers_abaixo) / len(outliers_abaixo) if outliers_abaixo else 0
    
    return {
        'categoria': categoria,
        'n': n,
        'q1': q1,
        'q2': q2,
        'q3': q3,
        'iqr': iqr,
        'whisker_sup': whisker_sup,
        'whisker_inf': whisker_inf,
        'outliers_acima': outliers_acima,
        'media_outliers_acima': media_outliers_acima,
        'outliers_abaixo': outliers_abaixo,
        'media_outliers_abaixo': media_outliers_abaixo,
        'min': min(dados) if dados else 0,
        'max': max(dados) if dados else 0
    }

# Calcular para ambas as categorias
stats_sim = calcular_boxplot(dados_chuva['Yes'], 'ChuvaHoje = Yes')
stats_nao = calcular_boxplot(dados_chuva['No'], 'ChuvaHoje = No')

# Criar arquivo de resposta
with open('06_boxplot_umidade_chuva.txt', 'w', encoding='utf-8') as f:
    f.write("=" * 90 + "\n")
    f.write("ANÁLISE DE BOX-PLOT: UMIDADE9 POR CHUVA HOJE\n")
    f.write("Desafio em Sala - Identificação de Outliers e Estatísticas de Caixa\n")
    f.write("=" * 90 + "\n\n")
    
    for stats in [stats_sim, stats_nao]:
        categoria = stats['categoria']
        
        f.write(f"GRUPO: {categoria}\n")
        f.write("-" * 90 + "\n\n")
        
        f.write(f"INFORMAÇÕES GERAIS:\n")
        f.write(f"  • Quantidade de registros: {stats['n']:,} observações\n")
        f.write(f"  • Valor mínimo: {stats['min']:.2f}%\n")
        f.write(f"  • Valor máximo: {stats['max']:.2f}%\n\n")
        
        f.write("=" * 90 + "\n")
        f.write("2. QUARTIS E MEDIDAS DO BOX-PLOT:\n")
        f.write("=" * 90 + "\n\n")
        
        f.write(f"  │\n")
        f.write(f"  │  ┌─────────────────────────────────────────┐\n")
        f.write(f"  │  │   BOX (CAIXA)                           │\n")
        f.write(f"  │  │   Contém 50% dos dados centrais         │\n")
        f.write(f"  │  │   (do Q1 ao Q3)                         │\n")
        f.write(f"  │  │                                         │\n")
        f.write(f"  │  │ Q1 ┃ ┌─────────────────────┐ Q3        │\n")
        f.write(f"  │  │    ┃ │      Q2 (MEDIANA)   │            │\n")
        f.write(f"  │  │    ┃ │      Linha interna  │            │\n")
        f.write(f"  ├──┃─┬──┼─┤                     ├─┬──┃────────┤ WHISKERS\n")
        f.write(f"  │ OUTLIERS│ WHISKER┬─────────────┬ WHISKER │ OUTLIERS│\n")
        f.write(f"  │ ABAIXO  │INFERIOR│    50%      │ SUPERIOR│ ACIMA   │\n")
        f.write(f"  └─────────────────────────────────────────┘\n\n")
        
        f.write(f"QUARTIL 1 (Q1) - 25º Percentil:\n")
        f.write(f"  Valor: {stats['q1']:.2f}%\n")
        f.write(f"  Significado: 25% dos dados estão abaixo deste valor\n")
        f.write(f"               75% dos dados estão acima deste valor\n\n")
        
        f.write(f"QUARTIL 2 (Q2) - MEDIANA - 50º Percentil:\n")
        f.write(f"  Valor: {stats['q2']:.2f}%\n")
        f.write(f"  Significado: Este é o valor CENTRAL dos dados\n")
        f.write(f"               50% dos dados estão abaixo e 50% acima\n\n")
        
        f.write(f"QUARTIL 3 (Q3) - 75º Percentil:\n")
        f.write(f"  Valor: {stats['q3']:.2f}%\n")
        f.write(f"  Significado: 75% dos dados estão abaixo deste valor\n")
        f.write(f"               25% dos dados estão acima deste valor\n\n")
        
        f.write(f"INTERVALO INTERQUARTIL (IQR):\n")
        f.write(f"  Cálculo: IQR = Q3 - Q1\n")
        f.write(f"  Valor: {stats['iqr']:.2f}%\n")
        f.write(f"  Significado: Amplitude da caixa (box)\n")
        f.write(f"               Representa a dispersão dos 50% centrais dos dados\n")
        f.write(f"               {'Dados muito concentrados' if stats['iqr'] < 10 else 'Dados moderadamente dispersos' if stats['iqr'] < 20 else 'Dados muito dispersos'}\n\n")
        
        f.write(f"WHISKER INFERIOR (Limite inferior da caixa com bigode):\n")
        f.write(f"  Cálculo: Whisker Inf = Q1 - 1.5 × IQR\n")
        f.write(f"  Valor: {stats['whisker_inf']:.2f}%\n")
        f.write(f"  Significado: Limite para detectar outliers ABAIXO\n")
        f.write(f"               Valores < {stats['whisker_inf']:.2f}% são considerados outliers\n\n")
        
        f.write(f"WHISKER SUPERIOR (Limite superior da caixa com bigode):\n")
        f.write(f"  Cálculo: Whisker Sup = Q3 + 1.5 × IQR\n")
        f.write(f"  Valor: {stats['whisker_sup']:.2f}%\n")
        f.write(f"  Significado: Limite para detectar outliers ACIMA\n")
        f.write(f"               Valores > {stats['whisker_sup']:.2f}% são considerados outliers\n\n")
        
        f.write("=" * 90 + "\n")
        f.write("3. OUTLIERS ACIMA (Acima do Whisker Superior):\n")
        f.write("=" * 90 + "\n\n")
        
        f.write(f"Quantidade de Outliers Acima: {len(stats['outliers_acima']):,} registros\n")
        f.write(f"Percentual do total: {(len(stats['outliers_acima'])/stats['n'])*100:.2f}%\n")
        
        if stats['outliers_acima']:
            f.write(f"Intervalo de valores: {min(stats['outliers_acima']):.2f}% a {max(stats['outliers_acima']):.2f}%\n\n")
        else:
            f.write(f"Intervalo de valores: Nenhum valor acima\n\n")
        
        f.write("=" * 90 + "\n")
        f.write("4. MÉDIA DOS OUTLIERS ACIMA:\n")
        f.write("=" * 90 + "\n\n")
        
        f.write(f"Média Aritmética: {stats['media_outliers_acima']:.2f}%\n")
        f.write(f"Significado: Valor médio dos {len(stats['outliers_acima']):,} registros que ultrapassam\n")
        f.write(f"             o whisker superior ({stats['whisker_sup']:.2f}%)\n")
        f.write(f"             Estes representam casos excecionalmente ALTOS de umidade\n\n")
        
        f.write("=" * 90 + "\n")
        f.write("5. OUTLIERS ABAIXO (Abaixo do Whisker Inferior):\n")
        f.write("=" * 90 + "\n\n")
        
        f.write(f"Quantidade de Outliers Abaixo: {len(stats['outliers_abaixo']):,} registros\n")
        f.write(f"Percentual do total: {(len(stats['outliers_abaixo'])/stats['n'])*100:.2f}%\n")
        
        if stats['outliers_abaixo']:
            f.write(f"Intervalo de valores: {min(stats['outliers_abaixo']):.2f}% a {max(stats['outliers_abaixo']):.2f}%\n\n")
        else:
            f.write(f"Intervalo de valores: Nenhum valor abaixo\n\n")
        
        f.write("=" * 90 + "\n")
        f.write("6. MÉDIA DOS OUTLIERS ABAIXO:\n")
        f.write("=" * 90 + "\n\n")
        
        f.write(f"Média Aritmética: {stats['media_outliers_abaixo']:.2f}%\n")
        
        if stats['outliers_abaixo']:
            f.write(f"Significado: Valor médio dos {len(stats['outliers_abaixo']):,} registros que ficam abaixo\n")
            f.write(f"             do whisker inferior ({stats['whisker_inf']:.2f}%)\n")
            f.write(f"             Estes representam casos excecionalmente BAIXOS de umidade\n\n")
        else:
            f.write(f"Significado: Não há outliers abaixo neste grupo\n")
            f.write(f"             Todos os valores estão >= {stats['whisker_inf']:.2f}%\n\n")
        
        f.write("\n" + "=" * 90 + "\n")
        f.write("RESUMO ESTATÍSTICO COMPLETO:\n")
        f.write("=" * 90 + "\n\n")
        
        f.write(f"{'Medida':<35} {'Valor':<20} {'Descrição':<35}\n")
        f.write("-" * 90 + "\n")
        f.write(f"{'Q1 (1º Quartil)':<35} {stats['q1']:<20.2f}% {'25% dos dados abaixo':<35}\n")
        f.write(f"{'Q2 (Mediana)':<35} {stats['q2']:<20.2f}% {'Valor central (50%)':<35}\n")
        f.write(f"{'Q3 (3º Quartil)':<35} {stats['q3']:<20.2f}% {'75% dos dados abaixo':<35}\n")
        f.write(f"{'IQR (Intervalo Interquartil)':<35} {stats['iqr']:<20.2f}% {'Amplitude da caixa':<35}\n")
        f.write(f"{'Whisker Inferior':<35} {stats['whisker_inf']:<20.2f}% {'Limite para outliers':<35}\n")
        f.write(f"{'Whisker Superior':<35} {stats['whisker_sup']:<20.2f}% {'Limite para outliers':<35}\n")
        f.write(f"{'Outliers Acima':<35} {len(stats['outliers_acima']):<20,} {'Registros excecionalmente altos':<35}\n")
        f.write(f"{'Média Outliers Acima':<35} {stats['media_outliers_acima']:<20.2f}% {'Valor médio dos altos':<35}\n")
        f.write(f"{'Outliers Abaixo':<35} {len(stats['outliers_abaixo']):<20,} {'Registros excecionalmente baixos':<35}\n")
        f.write(f"{'Média Outliers Abaixo':<35} {stats['media_outliers_abaixo']:<20.2f}% {'Valor médio dos baixos':<35}\n")
        
        f.write("\n" + "=" * 90 + "\n\n")
    
    # ==================== COMPARAÇÃO ENTRE GRUPOS ====================
    f.write("=" * 90 + "\n")
    f.write("ANÁLISE COMPARATIVA: DIAS COM CHUVA vs DIAS SEM CHUVA\n")
    f.write("=" * 90 + "\n\n")
    
    f.write("COMPARAÇÃO DE QUARTIS:\n")
    f.write(f"{'Medida':<25} {'Com Chuva (Yes)':<25} {'Sem Chuva (No)':<25} {'Diferença':<15}\n")
    f.write("-" * 90 + "\n")
    f.write(f"{'Q1':<25} {stats_sim['q1']:<25.2f} {stats_nao['q1']:<25.2f} {stats_sim['q1'] - stats_nao['q1']:<15.2f}\n")
    f.write(f"{'Q2 (Mediana)':<25} {stats_sim['q2']:<25.2f} {stats_nao['q2']:<25.2f} {stats_sim['q2'] - stats_nao['q2']:<15.2f}\n")
    f.write(f"{'Q3':<25} {stats_sim['q3']:<25.2f} {stats_nao['q3']:<25.2f} {stats_sim['q3'] - stats_nao['q3']:<15.2f}\n")
    f.write(f"{'IQR':<25} {stats_sim['iqr']:<25.2f} {stats_nao['iqr']:<25.2f} {stats_sim['iqr'] - stats_nao['iqr']:<15.2f}\n\n")
    
    f.write("COMPARAÇÃO DE OUTLIERS:\n")
    f.write(f"{'Medida':<35} {'Com Chuva':<25} {'Sem Chuva':<25}\n")
    f.write("-" * 90 + "\n")
    f.write(f"{'Outliers Acima':<35} {len(stats_sim['outliers_acima']):<25,} {len(stats_nao['outliers_acima']):<25,}\n")
    f.write(f"{'% de Outliers Acima':<35} {(len(stats_sim['outliers_acima'])/stats_sim['n'])*100:<25.2f}% {(len(stats_nao['outliers_acima'])/stats_nao['n'])*100:<25.2f}%\n")
    f.write(f"{'Outliers Abaixo':<35} {len(stats_sim['outliers_abaixo']):<25,} {len(stats_nao['outliers_abaixo']):<25,}\n")
    f.write(f"{'% de Outliers Abaixo':<35} {(len(stats_sim['outliers_abaixo'])/stats_sim['n'])*100:<25.2f}% {(len(stats_nao['outliers_abaixo'])/stats_nao['n'])*100:<25.2f}%\n\n")
    
    f.write("INTERPRETAÇÕES:\n\n")
    
    if abs(stats_sim['q2'] - stats_nao['q2']) > 5:
        f.write("🔍 DIFERENÇA SIGNIFICATIVA NA MEDIANA:\n")
        f.write(f"   Dias COM chuva têm mediana de {stats_sim['q2']:.2f}%\n")
        f.write(f"   Dias SEM chuva têm mediana de {stats_nao['q2']:.2f}%\n")
        f.write(f"   Diferença: {abs(stats_sim['q2'] - stats_nao['q2']):.2f}%\n")
        f.write(f"   Conclusão: {'Chuva está associada a MAIOR umidade' if stats_sim['q2'] > stats_nao['q2'] else 'Chuva está associada a MENOR umidade'}\n\n")
    else:
        f.write("🔍 MEDIANAS SIMILARES:\n")
        f.write(f"   Diferença de apenas {abs(stats_sim['q2'] - stats_nao['q2']):.2f}%\n")
        f.write(f"   Isso sugere que chuva não está fortemente associada a mudanças de umidade\n\n")
    
    f.write("📊 PADRÃO DE DISPERSÃO:\n")
    f.write(f"   {'Com chuva' if stats_sim['iqr'] < stats_nao['iqr'] else 'Sem chuva'} tem dados mais concentrados (IQR menor)\n")
    f.write(f"   Diferença: {abs(stats_sim['iqr'] - stats_nao['iqr']):.2f}%\n\n")
    
    total_outliers_chuva = len(stats_sim['outliers_acima']) + len(stats_sim['outliers_abaixo'])
    total_outliers_nochuva = len(stats_nao['outliers_acima']) + len(stats_nao['outliers_abaixo'])
    pct_outliers_chuva = (total_outliers_chuva / stats_sim['n']) * 100
    pct_outliers_nochuva = (total_outliers_nochuva / stats_nao['n']) * 100
    
    f.write("⚠️ PADRÃO DE OUTLIERS:\n")
    f.write(f"   Com chuva: {total_outliers_chuva:,} outliers total ({pct_outliers_chuva:.2f}%)\n")
    f.write(f"   Sem chuva: {total_outliers_nochuva:,} outliers total ({pct_outliers_nochuva:.2f}%)\n")
    f.write(f"   {'Dias com chuva têm MAIS casos extremos' if pct_outliers_chuva > pct_outliers_nochuva else 'Dias sem chuva têm MAIS casos extremos'}\n\n")

print("✓ Análise de Box-Plot com Outliers realizada!")
print("✓ Arquivo '06_boxplot_umidade_chuva.txt' criado com sucesso!")
