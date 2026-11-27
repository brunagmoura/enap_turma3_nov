import pandas as pd             # leitura e tratamento dos dados
import plotly.express as px     # gráficos interativos
import streamlit as st          # construção do painel

st.set_page_config(
    page_title='DashVacina',    # texto que aparece na aba do navegador
    layout='wide'               # usa a largura inteira da tela
)

df = pd.read_csv('vacinacao_corrigido.csv')

df['date'] = pd.to_datetime(df['date'])

df['location'] = df['location'].str.replace('BRAZIL', 'BRASIL')

st.title('DASHVACINA: Um Dashboard sobre os Dados de Vacinação')

fig1 = px.line(df,
        x = 'date',
        y = 'total_vaccinations',
        color = 'location',
        title = 'Total de pessoas vacinadas por país e data')

fig1.update_layout(xaxis_title = "Data",
                   yaxis_title = "Total de pessoas vacinadas")

df_filtro1 = df.query("location == 'BRASIL' or location == 'INDIA' or location == 'UNITED STATES'")

fig2 = px.pie(df_filtro1,
       values = 'people_fully_vaccinated',
       names = 'location',
       title = 'Dados de pessoas totalmente vacinadas')

df_filtro2 = df.query("location == 'ASIA' or location == 'CHINA'")

fig3 = px.histogram(df_filtro2,
             x = 'date',
             y = 'daily_vaccinations',
             color = 'location',
             barmode = 'group',
             title = 'Dados comparativos de pessoas diariamente vacinadas')

fig3.update_layout(xaxis_title = 'Data',
                   yaxis_title = 'Total')

st.plotly_chart(fig1)
st.plotly_chart(fig2)
st.plotly_chart(fig3)
