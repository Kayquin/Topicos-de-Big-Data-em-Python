import csv
from statistics import mean, median, stdev, variance

# Carregar dados do CSV
umidade9 = []
temperatura9 = []
velocidade_vento9 = []

with open('clima.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            if row['Umidade9'] != 'NA' and row['Umidade9'] != '':
                umidade9.append(float(row['Umidade9']))
        except:
            pass
        try:
            if row['Temperatura9'] != 'NA' and row['Temperatura9'] != '':
                temperatura9.append(float(row['Temperatura9']))
        except:
            pass
        try:
            if row['VelocidadeVento9'] != 'NA' and row['VelocidadeVento9'] != '':
                velocidade_vento9.append(float(row['VelocidadeVento9']))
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

# Criar arquivo de resposta
with open('04_respostas.txt', 'w', encoding='utf-8') as f:
    f.write("=" * 80 + "\n")
    f.write("ENTENDENDO O COMPORTAMENTO DOS DADOS\n")
    f.write("Análise dos dados: Umidade9, Temperatura9, VelocidadeVento9\n")
    f.write("=" * 80 + "\n\n")
    
    # ==================== UMIDADE9 ====================
    f.write("UMIDADE9 (Umidade às 9 da manhã)\n")
    f.write("-" * 80 + "\n")
    
    f.write(f"\n1. QUANTIDADE DE DADOS:\n")
    f.write(f"   Quantidade: {len(umidade9)} registros\n")
    f.write(f"   → SIGNIFICADO: Temos {len(umidade9)} medições válidas de umidade coletadas às 9 da manhã.\n")
    
    media_umidade = mean(umidade9) if umidade9 else 0
    f.write(f"\n2. MÉDIA:\n")
    f.write(f"   Valor: {media_umidade:.2f}%\n")
    f.write(f"   → SIGNIFICADO: Em média, a umidade às 9 da manhã é {media_umidade:.2f}%, indicando um ar\n")
    f.write(f"      relativamente seco a moderado durante as manhãs.\n")
    
    minimo_umidade = min(umidade9) if umidade9 else 0
    f.write(f"\n3. VALOR MÍNIMO:\n")
    f.write(f"   Valor: {minimo_umidade:.0f}%\n")
    f.write(f"   → SIGNIFICADO: O ar mais seco registrado foi apenas {minimo_umidade:.0f}% de umidade,\n")
    f.write(f"      indicando um dia extremamente seco.\n")
    
    maximo_umidade = max(umidade9) if umidade9 else 0
    f.write(f"\n4. VALOR MÁXIMO:\n")
    f.write(f"   Valor: {maximo_umidade:.0f}%\n")
    f.write(f"   → SIGNIFICADO: A umidade mais alta foi {maximo_umidade:.0f}%, indicando um ar muito úmido,\n")
    f.write(f"      provavelmente com chuva iminente ou após chuva.\n")
    
    mediana_umidade = median(umidade9) if umidade9 else 0
    f.write(f"\n5. MEDIANA:\n")
    f.write(f"   Valor: {mediana_umidade:.0f}%\n")
    f.write(f"   → SIGNIFICADO: A mediana de {mediana_umidade:.0f}% significa que metade dos dias tiveram\n")
    f.write(f"      umidade abaixo disso e metade acima. É o valor do meio da distribuição.\n")
    
    f.write(f"\n6. QUARTIS (25% e 75%) - DISTRIBUIÇÃO DOS DADOS:\n")
    q25_umidade = percentil(umidade9, 25)
    q75_umidade = percentil(umidade9, 75)
    iqr_umidade = q75_umidade - q25_umidade
    f.write(f"   25º percentil (Q1): {q25_umidade:.0f}%\n")
    f.write(f"   75º percentil (Q3): {q75_umidade:.0f}%\n")
    f.write(f"   Intervalo Interquartil (IQR): {iqr_umidade:.0f}%\n")
    f.write(f"   → SIGNIFICADO: 25% dos dias tiveram umidade ≤ {q25_umidade:.0f}% (mais secos)\n")
    f.write(f"      75% dos dias tiveram umidade ≤ {q75_umidade:.0f}% (ponto de distribuição)\n")
    f.write(f"      O IQR de {iqr_umidade:.0f}% mostra a dispersão dos dados centrais.\n")
    f.write(f"      Dados mais concentrados = menor IQR. Aqui há {iqr_umidade:.0f}% de variação no meio.\n")
    
    f.write(f"\n7. VARIÂNCIA E DESVIO PADRÃO:\n")
    variancia_umidade = variance(umidade9) if len(umidade9) > 1 else 0
    desvio_umidade = stdev(umidade9) if len(umidade9) > 1 else 0
    f.write(f"   Variância: {variancia_umidade:.2f}\n")
    f.write(f"   Desvio Padrão: {desvio_umidade:.2f}%\n")
    f.write(f"   Coeficiente de Variação: {(desvio_umidade/media_umidade)*100:.2f}%\n")
    f.write(f"   → SIGNIFICADO: O desvio padrão de {desvio_umidade:.2f}% indica o quanto os dados\n")
    f.write(f"      variam em relação à média. Uma variação de {(desvio_umidade/media_umidade)*100:.2f}% sugere\n")
    f.write(f"      {'ALTA variabilidade - manhãs muito diferentes entre si' if (desvio_umidade/media_umidade)*100 > 25 else 'MODERADA variabilidade na umidade das manhãs'}.\n")
    
    # ==================== TEMPERATURA9 ====================
    f.write("\n" + "=" * 80 + "\n")
    f.write("TEMPERATURA9 (Temperatura em °C às 9 da manhã)\n")
    f.write("-" * 80 + "\n")
    
    f.write(f"\n1. QUANTIDADE DE DADOS:\n")
    f.write(f"   Quantidade: {len(temperatura9)} registros\n")
    f.write(f"   → SIGNIFICADO: Temos {len(temperatura9)} medições válidas de temperatura coletadas às 9 da manhã.\n")
    
    media_temp = mean(temperatura9) if temperatura9 else 0
    f.write(f"\n2. MÉDIA:\n")
    f.write(f"   Valor: {media_temp:.2f}°C\n")
    f.write(f"   → SIGNIFICADO: A temperatura média às 9 da manhã é {media_temp:.2f}°C. Considerando\n")
    f.write(f"      que é early morning (9 AM), isso indica clima temperado a quente.\n")
    
    minimo_temp = min(temperatura9) if temperatura9 else 0
    f.write(f"\n3. VALOR MÍNIMO:\n")
    f.write(f"   Valor: {minimo_temp:.1f}°C\n")
    f.write(f"   → SIGNIFICADO: A manhã mais fria registrou {minimo_temp:.1f}°C, próximo do congelamento.\n")
    
    maximo_temp = max(temperatura9) if temperatura9 else 0
    f.write(f"\n4. VALOR MÁXIMO:\n")
    f.write(f"   Valor: {maximo_temp:.1f}°C\n")
    f.write(f"   → SIGNIFICADO: A manhã mais quente chegou a {maximo_temp:.1f}°C, indicando um dia\n")
    f.write(f"      muito quente ou início de vaga de calor.\n")
    
    mediana_temp = median(temperatura9) if temperatura9 else 0
    f.write(f"\n5. MEDIANA:\n")
    f.write(f"   Valor: {mediana_temp:.1f}°C\n")
    f.write(f"   → SIGNIFICADO: Metade das manhãs tiveram temperatura abaixo de {mediana_temp:.1f}°C\n")
    f.write(f"      e metade acima - este é o ponto central da distribuição.\n")
    
    f.write(f"\n6. QUARTIS (25% e 75%) - DISTRIBUIÇÃO DOS DADOS:\n")
    q25_temp = percentil(temperatura9, 25)
    q75_temp = percentil(temperatura9, 75)
    iqr_temp = q75_temp - q25_temp
    f.write(f"   25º percentil (Q1): {q25_temp:.1f}°C\n")
    f.write(f"   75º percentil (Q3): {q75_temp:.1f}°C\n")
    f.write(f"   Intervalo Interquartil (IQR): {iqr_temp:.1f}°C\n")
    f.write(f"   → SIGNIFICADO: 25% das manhãs ≤ {q25_temp:.1f}°C (mais frias)\n")
    f.write(f"      75% das manhãs ≤ {q75_temp:.1f}°C\n")
    f.write(f"      O IQR de {iqr_temp:.1f}°C mostra uma variação de {iqr_temp:.1f} graus entre\n")
    f.write(f"      o primeiro e terceiro quartis - indicando dispersão moderada.\n")
    
    f.write(f"\n7. VARIÂNCIA E DESVIO PADRÃO:\n")
    variancia_temp = variance(temperatura9) if len(temperatura9) > 1 else 0
    desvio_temp = stdev(temperatura9) if len(temperatura9) > 1 else 0
    f.write(f"   Variância: {variancia_temp:.2f}\n")
    f.write(f"   Desvio Padrão: {desvio_temp:.2f}°C\n")
    f.write(f"   Coeficiente de Variação: {(desvio_temp/media_temp)*100:.2f}%\n")
    f.write(f"   → SIGNIFICADO: O desvio padrão de {desvio_temp:.2f}°C significa que as temperaturas\n")
    f.write(f"      típicas variam ±{desvio_temp:.2f}°C em relação à média de {media_temp:.2f}°C.\n")
    f.write(f"      Uma variabilidade de {(desvio_temp/media_temp)*100:.2f}% indica\n")
    f.write(f"      {'ALTA variação térmica entre as manhãs' if (desvio_temp/media_temp)*100 > 20 else 'variação térmica moderada'}.\n")
    
    # ==================== VELOCIDADE VENTO9 ====================
    f.write("\n" + "=" * 80 + "\n")
    f.write("VELOCIDADE VENTO9 (Velocidade do vento em km/h às 9 da manhã)\n")
    f.write("-" * 80 + "\n")
    
    f.write(f"\n1. QUANTIDADE DE DADOS:\n")
    f.write(f"   Quantidade: {len(velocidade_vento9)} registros\n")
    f.write(f"   → SIGNIFICADO: Temos {len(velocidade_vento9)} medições válidas de velocidade do vento coletadas às 9 da manhã.\n")
    
    media_vento = mean(velocidade_vento9) if velocidade_vento9 else 0
    f.write(f"\n2. MÉDIA:\n")
    f.write(f"   Valor: {media_vento:.2f} km/h\n")
    f.write(f"   → SIGNIFICADO: A velocidade média do vento às 9 da manhã é {media_vento:.2f} km/h.\n")
    f.write(f"      Isso corresponde a uma brisa {'leve' if media_vento < 20 else 'moderada' if media_vento < 35 else 'forte'}.\n")
    
    minimo_vento = min(velocidade_vento9) if velocidade_vento9 else 0
    f.write(f"\n3. VALOR MÍNIMO:\n")
    f.write(f"   Valor: {minimo_vento:.0f} km/h\n")
    f.write(f"   → SIGNIFICADO: Os dias mais calmos tiveram vento de apenas {minimo_vento:.0f} km/h,\n")
    f.write(f"      próximo a calmaria ou brisa muito leve.\n")
    
    maximo_vento = max(velocidade_vento9) if velocidade_vento9 else 0
    f.write(f"\n4. VALOR MÁXIMO:\n")
    f.write(f"   Valor: {maximo_vento:.0f} km/h\n")
    f.write(f"   → SIGNIFICADO: A máxima velocidade do vento foi {maximo_vento:.0f} km/h,\n")
    f.write(f"      correspondendo a {'uma brisa forte' if maximo_vento < 40 else 'um vento muito forte'}.\n")
    
    mediana_vento = median(velocidade_vento9) if velocidade_vento9 else 0
    f.write(f"\n5. MEDIANA:\n")
    f.write(f"   Valor: {mediana_vento:.1f} km/h\n")
    f.write(f"   → SIGNIFICADO: Metade das manhãs tiveram vento ≤ {mediana_vento:.1f} km/h\n")
    f.write(f"      e metade > {mediana_vento:.1f} km/h. Este é o valor central.\n")
    
    f.write(f"\n6. QUARTIS (25% e 75%) - DISTRIBUIÇÃO DOS DADOS:\n")
    q25_vento = percentil(velocidade_vento9, 25)
    q75_vento = percentil(velocidade_vento9, 75)
    iqr_vento = q75_vento - q25_vento
    f.write(f"   25º percentil (Q1): {q25_vento:.1f} km/h\n")
    f.write(f"   75º percentil (Q3): {q75_vento:.1f} km/h\n")
    f.write(f"   Intervalo Interquartil (IQR): {iqr_vento:.1f} km/h\n")
    f.write(f"   → SIGNIFICADO: 25% das manhãs tiveram vento ≤ {q25_vento:.1f} km/h (manhãs mais calmas)\n")
    f.write(f"      75% das manhãs tiveram vento ≤ {q75_vento:.1f} km/h\n")
    f.write(f"      O IQR de {iqr_vento:.1f} km/h mostra {'ALTA' if iqr_vento > 15 else 'MODERADA'} variabilidade\n")
    f.write(f"      nas condições de vento entre as manhãs.\n")
    
    f.write(f"\n7. VARIÂNCIA E DESVIO PADRÃO:\n")
    variancia_vento = variance(velocidade_vento9) if len(velocidade_vento9) > 1 else 0
    desvio_vento = stdev(velocidade_vento9) if len(velocidade_vento9) > 1 else 0
    f.write(f"   Variância: {variancia_vento:.2f}\n")
    f.write(f"   Desvio Padrão: {desvio_vento:.2f} km/h\n")
    f.write(f"   Coeficiente de Variação: {(desvio_vento/media_vento)*100:.2f}%\n")
    f.write(f"   → SIGNIFICADO: O desvio padrão de {desvio_vento:.2f} km/h indica que a velocidade do vento\n")
    f.write(f"      típica varia ±{desvio_vento:.2f} km/h em relação à média de {media_vento:.2f} km/h.\n")
    f.write(f"      Uma variabilidade de {(desvio_vento/media_vento)*100:.2f}% sugere\n")
    f.write(f"      {'EXTREMAMENTE ALTA variação' if (desvio_vento/media_vento)*100 > 50 else 'ALTA variação' if (desvio_vento/media_vento)*100 > 30 else 'MODERADA variação'} nas condições de vento.\n")
    
    # ==================== INTERPRETAÇÃO METEOROLÓGICA ====================
    f.write("\n" + "=" * 80 + "\n")
    f.write("ANÁLISE METEOROLÓGICA: COMPORTAMENTO DAS MANHÃS\n")
    f.write("=" * 80 + "\n\n")
    
    f.write("COMO METEOROLOGISTAS DESCREVERÍAMOS AS MANHÃS:\n\n")
    
    f.write("1. CARACTERÍSTICAS GERAIS:\n")
    f.write(f"   • As manhãs apresentam temperatura média de {media_temp:.1f}°C, caracterizando\n")
    f.write(f"     um clima temperado a subtropical.\n")
    f.write(f"   • A umidade média de {media_umidade:.0f}% indica ar moderadamente úmido, típico\n")
    f.write(f"     de manhãs em regiões com influência marítima ou continental.\n")
    f.write(f"   • Vento médio de {media_vento:.1f} km/h caracteriza brisas leves a moderadas.\n\n")
    
    f.write("2. VARIABILIDADE SAZONAL/CLIMÁTICA:\n")
    f.write(f"   • Amplitude térmica de {maximo_temp - minimo_temp:.1f}°C (de {minimo_temp:.1f}°C a {maximo_temp:.1f}°C)\n")
    f.write(f"     sugere presença de estações bem definidas ou transições climáticas.\n")
    f.write(f"   • A variação de umidade de {minimo_umidade:.0f}% a {maximo_umidade:.0f}% ({maximo_umidade - minimo_umidade:.0f} pontos percentuais)\n")
    f.write(f"     indica períodos de seca e períodos úmidos distintos.\n")
    f.write(f"   • Velocidade de vento variando de {minimo_vento:.0f} a {maximo_vento:.0f} km/h\n")
    f.write(f"     reflete mudanças significativas nos padrões de pressão atmosférica.\n\n")
    
    f.write("3. PADRÕES TÍPICOS:\n")
    f.write(f"   • A distribuição (Q1={q25_temp:.1f}°C, Mediana={mediana_temp:.1f}°C, Q3={q75_temp:.1f}°C)\n")
    f.write(f"     mostra que a maioria das manhãs está na faixa de {q25_temp:.1f}°C a {q75_temp:.1f}°C.\n")
    f.write(f"   • Umidade concentrada entre {q25_umidade:.0f}% e {q75_umidade:.0f}% indica\n")
    f.write(f"     predominância de manhãs com umidade moderada.\n")
    f.write(f"   • Vento concentrado entre {q25_vento:.1f} e {q75_vento:.1f} km/h\n")
    f.write(f"     caracteriza condições não extremas.\n\n")
    
    f.write("4. CONCLUSÃO METEOROLÓGICA:\n")
    cv_temp = (desvio_temp/media_temp)*100
    cv_vento = (desvio_vento/media_vento)*100
    transicoes_temp = 'variações significativas' if cv_temp > 25 else 'variações moderadas'
    tipo_variacao_vento = 'variabilidade extremamente alta' if cv_vento > 50 else 'variabilidade alta' if cv_vento > 30 else 'variabilidade moderada'
    f.write(f"   Este conjunto de dados reflete um clima com '{transicoes_temp}' nas\n")
    f.write(f"   temperaturas matutinas e '{tipo_variacao_vento}' nas condições\n")
    f.write(f"   de vento. As manhãs são predominantemente temperadas, com umidade moderada a alta,\n")
    f.write(f"   e ventilação regular - características de um clima subtropical a temperado\n")
    f.write(f"   que experimenta variações sazonais significativas ao longo do período observado.\n")

print("✓ Análise completa realizada!")
print("✓ Arquivo '04_respostas.txt' criado com sucesso!")
