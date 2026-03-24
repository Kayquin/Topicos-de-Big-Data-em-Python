import pandas as pd
import matplotlib.pyplot as plt

# Carregar o dataset
df = pd.read_csv('clima.csv', na_values='NA')


def getMinMax(dataframe, campo, operacao):
	"""Retorna o valor mínimo ou máximo de uma coluna numérica.

	Args:
		dataframe (pd.DataFrame): DataFrame com os dados.
		campo (str): Nome da coluna desejada.
		operacao (str): "min" para mínimo ou "max" para máximo.

	Returns:
		float: Valor mínimo ou máximo da coluna.
	"""
	if campo not in dataframe.columns:
		raise ValueError(f"Campo '{campo}' não existe no dataset.")

	operacao_normalizada = operacao.strip().lower()
	if operacao_normalizada not in ('min', 'max'):
		raise ValueError("A operação deve ser 'min' ou 'max'.")

	serie_numerica = pd.to_numeric(dataframe[campo], errors='coerce').dropna()
	if serie_numerica.empty:
		raise ValueError(f"Campo '{campo}' não possui valores numéricos válidos.")

	if operacao_normalizada == 'min':
		return serie_numerica.min()
	return serie_numerica.max()

# 1. Quantas linhas e colunas o dataset possui?
print("1. Quantas linhas e colunas o dataset possui?")
print(f"Linhas: {df.shape[0]}, Colunas: {df.shape[1]}")
print()

# 2. Quais são os tipos de dados?
print("2. Quais são os tipos de dados?")
print(df.dtypes)
print()

# 3. Visualizar apenas as colunas: ChuvaHoje, VelocidadeVento9, Umidade9
print("3. Visualizar apenas as colunas: ChuvaHoje, VelocidadeVento9, Umidade9")
print(df[['ChuvaHoje', 'VelocidadeVento9', 'Umidade9']].head(10))  # Mostrando as primeiras 10 linhas para visualização
print()

# 4. Mostrar apenas os dias em que: Choveu e VelocidadeVento9 entre 35 e 135
print("4. Mostrar apenas os dias em que: Choveu e VelocidadeVento9 entre 35 e 135")
filtered4 = df[(df['ChuvaHoje'] == 'Yes') & (df['VelocidadeVento9'] >= 35) & (df['VelocidadeVento9'] <= 135)]
print(filtered4[['Data', 'ChuvaHoje', 'VelocidadeVento9']].head(10))  # Mostrando as primeiras 10 linhas
print()

# 5. Mostrar apenas os dias em que: Não choveu e Umidade9 > 80
print("5. Mostrar apenas os dias em que: Não choveu e Umidade9 > 80")
filtered5 = df[(df['ChuvaHoje'] == 'No') & (df['Umidade9'] > 80)]
print(filtered5[['Data', 'ChuvaHoje', 'Umidade9']].head(10))  # Mostrando as primeiras 10 linhas
print()

# 6. ENTENDENDO O COMPORTAMENTO DOS DADOS
print("6. ENTENDENDO O COMPORTAMENTO DOS DADOS")

min_temp = pd.to_numeric(df['MinTemp'], errors='coerce').dropna()

# 1) 10 primeiras temperaturas de MinTemp
print("1. 10 primeiras temperaturas de MinTemp:")
print(min_temp.head(10).to_string(index=False))
print()

# 2) Tipo de informação representada pela coluna
print("2. Tipo de informação da coluna MinTemp:")
print("MinTemp representa uma variável numérica quantitativa contínua (temperatura em graus).")
print()

# 3) Medidas estatísticas solicitadas
media_min_temp = min_temp.mean()
mediana_min_temp = min_temp.median()
desvio_padrao_min_temp = min_temp.std()
minimo_min_temp = getMinMax(df, 'MinTemp', 'min')
maximo_min_temp = getMinMax(df, 'MinTemp', 'max')

print("3. Medidas estatísticas de MinTemp:")
print(f"Média: {media_min_temp:.2f}")
print(f"Mediana: {mediana_min_temp:.2f}")
print(f"Desvio Padrão: {desvio_padrao_min_temp:.2f}")
print(f"Mínimo: {minimo_min_temp:.2f}")
print(f"Máximo: {maximo_min_temp:.2f}")
print()

# 4) Frequência das temperaturas mínimas (12 mais frequentes)
frequencia_min_temp = min_temp.value_counts().head(12)
temperatura_mais_frequente = frequencia_min_temp.index[0]
ocorrencias_mais_frequente = frequencia_min_temp.iloc[0]

print("4. As 12 temperaturas mínimas mais frequentes:")
print(frequencia_min_temp.to_string())
print()
print("Existe alguma temperatura que aparece muitas vezes?")
print(
	f"Sim. A temperatura mínima {temperatura_mais_frequente:.1f} aparece "
	f"{ocorrencias_mais_frequente} vezes."
)
print()

# Respostas com base nos resultados
print("Respostas com base nos resultados:")
print(f"1. Em média, a temperatura mínima registrada foi {media_min_temp:.2f}.")
print(
	f"2. As temperaturas mínimas variam {'muito' if desvio_padrao_min_temp >= 7 else 'pouco'} "
	f"(desvio padrão = {desvio_padrao_min_temp:.2f})."
)
print(f"3. A menor temperatura registrada foi {minimo_min_temp:.2f}.")
print(f"4. A maior temperatura mínima registrada foi {maximo_min_temp:.2f}.")
print(
	"5. A maioria das temperaturas mínimas está "
	f"{'relativamente próxima da média' if desvio_padrao_min_temp < 7 else 'mais espalhada em torno da média'}."
)
print()

print("ENTENDENDO O COMPORTAMENTO DOS DADOS - Conclusão")
print(f"1. A temperatura mínima média observada foi aproximadamente {media_min_temp:.2f}.")
print(f"2. As temperaturas variaram entre {minimo_min_temp:.2f} e {maximo_min_temp:.2f}.")
print(
	f"3. O desvio padrão indica que as temperaturas são "
	f"{'mais homogêneas' if desvio_padrao_min_temp < 7 else 'mais dispersas'} "
	f"({desvio_padrao_min_temp:.2f})."
)
print(
	f"4. A temperatura mínima mais frequente foi {temperatura_mais_frequente:.1f} "
	f"({ocorrencias_mais_frequente} ocorrências)."
)
print()


def calcular_estatisticas_boxplot(serie):
	"""Calcula estatísticas do box-plot para uma série numérica."""
	q1 = serie.quantile(0.25)
	q2 = serie.quantile(0.50)
	q3 = serie.quantile(0.75)
	iqr = q3 - q1

	limite_inferior = q1 - 1.5 * iqr
	limite_superior = q3 + 1.5 * iqr

	whisker_inferior = serie[serie >= limite_inferior].min()
	whisker_superior = serie[serie <= limite_superior].max()

	outliers_abaixo = serie[serie < limite_inferior]
	outliers_acima = serie[serie > limite_superior]

	return {
		'q1': q1,
		'q2': q2,
		'q3': q3,
		'iqr': iqr,
		'limite_inferior': limite_inferior,
		'limite_superior': limite_superior,
		'whisker_inferior': whisker_inferior,
		'whisker_superior': whisker_superior,
		'qtd_outliers_acima': outliers_acima.shape[0],
		'media_outliers_acima': outliers_acima.mean(),
		'qtd_outliers_abaixo': outliers_abaixo.shape[0],
		'media_outliers_abaixo': outliers_abaixo.mean(),
	}


print("7. DESAFIO EM SALA - BOXPLOT POR CHUVAHOJE (SIM/NAO)")

dados_boxplot = df[['ChuvaHoje', 'MinTemp']].copy()
dados_boxplot['MinTemp'] = pd.to_numeric(dados_boxplot['MinTemp'], errors='coerce')
dados_boxplot = dados_boxplot.dropna(subset=['ChuvaHoje', 'MinTemp'])
dados_boxplot = dados_boxplot[dados_boxplot['ChuvaHoje'].isin(['Yes', 'No'])]
dados_boxplot['ChuvaHojePT'] = dados_boxplot['ChuvaHoje'].map({'Yes': 'Sim', 'No': 'Nao'})

# Box-plot comparando MinTemp entre dias com e sem chuva.
grupos_plot = ['Nao', 'Sim']
dados_plot = [
	dados_boxplot[dados_boxplot['ChuvaHojePT'] == grupo]['MinTemp']
	for grupo in grupos_plot
]

plt.figure(figsize=(8, 5))
box = plt.boxplot(dados_plot, tick_labels=grupos_plot, patch_artist=True)
cores = ['#4C78A8', '#F58518']
for patch, cor in zip(box['boxes'], cores):
	patch.set_facecolor(cor)

plt.title('Box-plot de MinTemp por ChuvaHoje')
plt.xlabel('ChuvaHoje')
plt.ylabel('MinTemp (graus)')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.savefig('boxplot_chuvahoje_minTemp.png', dpi=150)
plt.close()
print("Box-plot salvo em: boxplot_chuvahoje_minTemp.png")

for grupo in grupos_plot:
	serie_grupo = dados_boxplot[dados_boxplot['ChuvaHojePT'] == grupo]['MinTemp']
	if serie_grupo.empty:
		print(f"Grupo {grupo}: sem dados disponiveis.")
		print()
		continue

	estatisticas = calcular_estatisticas_boxplot(serie_grupo)

	print(f"Grupo ChuvaHoje = {grupo}")
	print(f"Q1: {estatisticas['q1']:.2f}")
	print(f"Q2 (mediana): {estatisticas['q2']:.2f}")
	print(f"Q3: {estatisticas['q3']:.2f}")
	print(f"IQR: {estatisticas['iqr']:.2f}")
	print(f"Whisker inferior: {estatisticas['whisker_inferior']:.2f}")
	print(f"Whisker superior: {estatisticas['whisker_superior']:.2f}")
	print(f"Quantidade de outliers acima: {estatisticas['qtd_outliers_acima']}")
	print(
		"Media dos outliers acima: "
		f"{estatisticas['media_outliers_acima']:.2f}"
		if pd.notna(estatisticas['media_outliers_acima'])
		else "Media dos outliers acima: sem outliers"
	)
	print(f"Quantidade de outliers abaixo: {estatisticas['qtd_outliers_abaixo']}")
	print(
		"Media dos outliers abaixo: "
		f"{estatisticas['media_outliers_abaixo']:.2f}"
		if pd.notna(estatisticas['media_outliers_abaixo'])
		else "Media dos outliers abaixo: sem outliers"
	)
	print()