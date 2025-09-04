import streamlit as st
import pandas as pd
import json
import plotly.express as px


def aba_geografica():
    st.subheader("Análise Geográfica das Avaliações")

    df = pd.read_csv("data/dados_geograficos_preprocessados.csv")
    df = df.dropna(subset=['customer_state', 'review_score', 'sentimento'])

    with open("brazil_geo.json", "r", encoding="utf-8") as f:
        geojson_br = json.load(f)

    df_estado_sentimento = df[df['sentimento'] != 'sem_comentario']
    estado_total = df_estado_sentimento.groupby('customer_state').size()

    estado_neg = df_estado_sentimento[df_estado_sentimento['sentimento'] == 'negativo'].groupby('customer_state').size()
    proporcao_neg = (estado_neg / estado_total).dropna().reset_index()
    proporcao_neg.columns = ['Estado', 'Proporção Negativa']

    estado_pos = df_estado_sentimento[df_estado_sentimento['sentimento'] == 'positivo'].groupby('customer_state').size()
    proporcao_pos = (estado_pos / estado_total).dropna().reset_index()
    proporcao_pos.columns = ['Estado', 'Proporção Positiva']

    fig_neg = px.choropleth(
        proporcao_neg,
        geojson=geojson_br,
        locations='Estado',
        featureidkey='id',
        color='Proporção Negativa',
        color_continuous_scale='Reds',
        scope='south america',
        title='Proporção de Avaliações Negativas por Estado'
    )
    fig_neg.update_geos(fitbounds="locations", visible=False)

    fig_pos = px.choropleth(
        proporcao_pos,
        geojson=geojson_br,
        locations='Estado',
        featureidkey='id',
        color='Proporção Positiva',
        color_continuous_scale='Greens',
        scope='south america',
        title='Proporção de Avaliações Positivas por Estado'
    )
    fig_pos.update_geos(fitbounds="locations", visible=False)

    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(fig_neg, use_container_width=True)
    with col2:
        st.plotly_chart(fig_pos, use_container_width=True)

    st.markdown("### Quantidade de Avaliações por Estado")
    avaliacoes_estado = df['customer_state'].value_counts().reset_index()
    avaliacoes_estado.columns = ['Estado', 'Total de Avaliações']

    fig_qtd = px.bar(
        avaliacoes_estado.sort_values('Total de Avaliações', ascending=True),
        x='Total de Avaliações',
        y='Estado',
        orientation='h',
        color='Total de Avaliações',
        color_continuous_scale='Viridis',
        title='Quantidade de Avaliações por Estado'
    )
    fig_qtd.update_layout(height=500, yaxis=dict(categoryorder='total ascending'))
    st.plotly_chart(fig_qtd, use_container_width=True)
