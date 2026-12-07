
import pandas as pd
import plotly.express as px
import streamlit as st

# Carregar os dados
car_data = pd.read_csv('vehicles_us.csv')

# Cabeçalho do aplicativo
st.header('Análise de anúncios de veículos')

# Descrição do aplicativo
st.write('Explore os dados de vendas de veículos nos Estados Unidos.')

# Botão para criar o histograma
hist_button = st.button('Criar histograma')

if hist_button:
    st.write('Distribuição da distância percorrida pelos veículos')

    fig = px.histogram(
        car_data,
        x='odometer',
        title='Distribuição da quilometragem',
        labels={'odometer': 'Distância percorrida (milhas)'}
    )

    st.plotly_chart(fig)

# Botão para criar o gráfico de dispersão
scatter_button = st.button('Criar gráfico de dispersão')

if scatter_button:
    st.write('Relação entre quilometragem e preço dos veículos')

    fig = px.scatter(
        car_data,
        x='odometer',
        y='price',
        title='Quilometragem versus preço',
        labels={
            'odometer': 'Distância percorrida (milhas)',
            'price': 'Preço (US$)'
        }
    )

    st.plotly_chart(fig)
