# =============================================================================
# DASHVACINA: Dashboard sobre os Dados de Vacinação contra a COVID-19
# Desafio 1 - Curso de Python (Enap)
#
# Como publicar:
#   1. Coloque este arquivo (main.py), o requirements.txt e o arquivo CSV
#      na mesma pasta do repositório "desafio1" no GitHub.
#   2. No streamlit.io, crie um novo app apontando para o repositório,
#      a branch "main" e o arquivo "main.py".
# =============================================================================


# -----------------------------------------------------------------------------
# 1. BIBLIOTECAS
# -----------------------------------------------------------------------------
import pandas as pd             # leitura e tratamento dos dados
import plotly.express as px     # gráficos interativos
import streamlit as st          # construção do painel


# -----------------------------------------------------------------------------
# 2. CONFIGURAÇÃO DA PÁGINA
# Atenção: o set_page_config precisa ser o PRIMEIRO comando do streamlit.
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title='DashVacina',    # texto que aparece na aba do navegador
    layout='wide'               # usa a largura inteira da tela
)


# -----------------------------------------------------------------------------
# 3. LEITURA DOS DADOS
# O arquivo CSV deve estar na mesma pasta deste main.py no GitHub.
# Se o nome do seu arquivo for diferente, troque apenas a linha abaixo.
# -----------------------------------------------------------------------------
ARQUIVO = 'vacinacao_corrigido.csv'

df = pd.read_csv(ARQUIVO)


# -----------------------------------------------------------------------------
# 4. LIMPEZA DOS DADOS
# -----------------------------------------------------------------------------

# 4.1 Datas: a coluna 'date' vem como texto e é convertida para data
df['date'] = pd.to_datetime(df['date'])

# 4.2 Números: as colunas usadas nos gráficos vêm como texto, por causa da
# palavra 'none'. O errors='coerce' transforma em NaN (valor ausente) tudo o
# que não puder virar número.
colunas_numericas = ['total_vaccinations', 'people_fully_vaccinated', 'daily_vaccinations']

for col in colunas_numericas:
    df[col] = pd.to_numeric(df[col], errors='coerce')

# 4.3 Nomes dos países: a mesma localidade aparece escrita de várias formas
# (ex.: ' Afghanistan ', 'BrAzil', 'brasil'). A ordem dos passos importa.
df['location'] = df['location'].str.strip()                       # tira espaços do começo e do fim
df['location'] = df['location'].str.upper()                       # deixa tudo em maiúsculas
df['location'] = df['location'].str.replace('BRAZIL', 'BRASIL')   # junta BRAZIL e BRASIL


# -----------------------------------------------------------------------------
# 5. TÍTULO DO PAINEL
# -----------------------------------------------------------------------------
st.title('DASHVACINA: Um Dashboard sobre os Dados de Vacinação')
st.write('Fonte: Our World in Data - dados de vacinação contra a COVID-19.')


# -----------------------------------------------------------------------------
# 6. GRÁFICO 1 - Total de vacinações por data e local (gráfico de série)
# Observação: 'total_vaccinations' conta DOSES aplicadas (uma pessoa pode ter
# tomado mais de uma). A base também inclui regiões, como WORLD e ASIA.
# -----------------------------------------------------------------------------
fig1 = px.line(
    df,
    x='date',
    y='total_vaccinations',
    color='location',
    title='Total de vacinações por data e local'
)
fig1.update_layout(xaxis_title='Data', yaxis_title='Total de doses aplicadas')

st.plotly_chart(fig1, width='stretch')


# -----------------------------------------------------------------------------
# 7. GRÁFICO 2 - Pessoas totalmente vacinadas: Brasil, Índia e Estados Unidos
# Como 'people_fully_vaccinated' é uma coluna ACUMULADA (o total até cada dia),
# usa-se o maior valor de cada país, que corresponde ao total mais recente.
# Somar todos os dias geraria um número sem significado.
# -----------------------------------------------------------------------------
df_filtro1 = df.query('location == "BRASIL" or location == "INDIA" or location == "UNITED STATES"')

totais_vacinados = (
    df_filtro1
    .groupby('location')['people_fully_vaccinated']
    .max()                      # o maior valor acumulado de cada país
    .reset_index()              # volta a ser uma tabela, com 'location' como coluna
)

fig2 = px.pie(
    totais_vacinados,
    values='people_fully_vaccinated',
    names='location',
    title='Pessoas totalmente vacinadas - total mais recente (Brasil, Índia e EUA)'
)

st.plotly_chart(fig2, width='stretch')


# -----------------------------------------------------------------------------
# 8. GRÁFICO 3 - Vacinações diárias: Ásia e China (histograma)
# O histograma agrupa as datas em intervalos e soma as vacinações de cada um.
# Observação: a China faz parte da Ásia, então o total da Ásia já inclui a China.
# -----------------------------------------------------------------------------
df_filtro2 = df.query('location == "ASIA" or location == "CHINA"')

fig3 = px.histogram(
    df_filtro2,
    x='date',
    y='daily_vaccinations',
    color='location',
    barmode='group',            # barras lado a lado, em vez de empilhadas
    title='Vacinações diárias somadas por período - Ásia e China'
)
fig3.update_layout(xaxis_title='Data', yaxis_title='Total de doses no período')

st.plotly_chart(fig3, width='stretch')
