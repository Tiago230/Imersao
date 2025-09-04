# src/visoes.py

import streamlit as st
import plotly.express as px
import pandas as pd
import re
from collections import Counter
import json

COR_ROXO = "#350866"
COR_LARANJA = "#FF6F17"

# Visão Geral
def aba_visao_geral(df_filtrado):
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Distribuição das Notas")
        fig = px.histogram(df_filtrado, x="review_score", color_discrete_sequence=[COR_ROXO])
        fig.update_layout(yaxis_title="Quantidade")
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("Distribuição dos Sentimentos")
        sentimento_prop = df_filtrado['sentimento'].value_counts(normalize=True).reset_index()
        sentimento_prop.columns = ['sentimento', 'proporcao']
        sentimento_prop = sentimento_prop[sentimento_prop['sentimento'] != 'sem_comentario']
        fig = px.bar(sentimento_prop, x='sentimento', y='proporcao', text='proporcao',
                     color='sentimento',
                     labels={"sentimento": "Sentimento", "proporcao": "Proporção"},
                     color_discrete_sequence=px.colors.qualitative.Pastel)
        fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')
        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Sentimento por Nota")
    tabela = df_filtrado.groupby(['review_score', 'sentimento']).size().unstack().fillna(0)
    tabela = tabela.drop(columns=['sem_comentario'], errors='ignore')
    tabela_norm = tabela.div(tabela.sum(axis=1), axis=0).reset_index().melt(id_vars='review_score')
    fig = px.bar(tabela_norm, x='review_score', y='value', color='sentimento', barmode='stack',
                 labels={"review_score": "Nota", "value": "Proporção"},
                 color_discrete_sequence=["#E74C3C", "#95A5A6", "#2ECC71"])
    fig.update_layout(yaxis_title="Proporção")
    st.plotly_chart(fig, use_container_width=True)

# Comentários

def aba_comentarios(df_filtrado):
    st.subheader("Comentários Filtrados")

    categorias_disponiveis = df_filtrado['Categoria Traduzida'].dropna().unique()
    categorias_selecionadas = st.multiselect("Filtrar por Categoria:", options=sorted(categorias_disponiveis))

    if categorias_selecionadas:
        df_filtrado = df_filtrado[df_filtrado['Categoria Traduzida'].isin(categorias_selecionadas)]

    palavra_chave = st.text_input("Buscar por palavra-chave:").lower().strip()
    if palavra_chave:
        df_filtrado = df_filtrado[df_filtrado['comment_clean'].str.contains(palavra_chave, na=False)]

    st.write(f"Exibindo {len(df_filtrado)} comentários")

    if not df_filtrado.empty:
        df_visualizar = df_filtrado.rename(columns={
            'review_score': 'Nota',
            'sentimento': 'Sentimento',
            'review_comment_message': 'Comentário',
            'Categoria Traduzida': 'Categoria'
        })
        st.dataframe(df_visualizar[['Nota', 'Sentimento', 'Categoria', 'Comentário']])
    else:
        st.write("Nenhum comentário encontrado com os filtros aplicados.")

# Tópicos Frequentes

def aba_topicos(df_filtrado):
    st.subheader("Tópicos Frequentes")
    palavras = []
    for comentario in df_filtrado['comment_clean']:
        palavras.extend(re.findall(r"\b\w+\b", comentario))
    palavras_filtradas = [p for p in palavras if len(p) > 3 and not p.isdigit()]
    contagem = Counter(palavras_filtradas)
    df_topicos = pd.DataFrame(contagem.most_common(20), columns=['Palavra', 'Frequência'])
    fig = px.bar(df_topicos, x='Palavra', y='Frequência', color='Frequência', color_continuous_scale='Purples')
    st.plotly_chart(fig, use_container_width=True)

# Notificações

def aba_notificacoes(df_notificacoes):
    st.subheader("Notificações de Clientes Insatisfeitos")
    col1, col2 = st.columns([3, 1])
    with col1:
        st.dataframe(df_notificacoes.head(10), use_container_width=True)
    with col2:
        st.metric(label="Total de Notificações", value=len(df_notificacoes))
        st.download_button("Baixar CSV",
                           data=df_notificacoes.to_csv(index=False).encode('utf-8'),
                           file_name="notificacoes_clientes_insatisfeitos.csv",
                           mime="text/csv")

# Categorias

def aba_categorias(df_reviews):
    st.subheader("Categorias de Produtos")

    categorias_validas = df_reviews['Categoria Traduzida'].value_counts()
    categorias_validas = categorias_validas[categorias_validas >= 30].index
    df_cat = df_reviews[df_reviews['Categoria Traduzida'].isin(categorias_validas)]

    media_notas = df_cat.groupby('Categoria Traduzida')['review_score'].mean()

    positivas = df_cat[df_cat['review_score'].isin([4, 5])]
    prop_positivas = positivas.groupby('Categoria Traduzida').size() / df_cat.groupby('Categoria Traduzida').size()
    prop_positivas = prop_positivas.dropna().sort_values(ascending=False).reset_index()
    prop_positivas.columns = ['Categoria', 'Proporcao']
    prop_positivas['Nota Média'] = prop_positivas['Categoria'].map(media_notas)

    fig1 = px.bar(
        prop_positivas.head(10),
        x='Proporcao', y='Categoria', orientation='h',
        title='Top 10 Categorias com Maior Proporção Positiva',
        color_discrete_sequence=[COR_ROXO],
        hover_data={'Proporcao': ':.2%', 'Nota Média': ':.2f'}
    )
    fig1.update_traces(text=prop_positivas['Proporcao'].head(10).apply(lambda x: f"{x:.2%}"), textposition='outside')
    fig1.update_layout(yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig1, use_container_width=True)

    negativas = df_cat[df_cat['review_score'].isin([1, 2])]
    prop_negativas = negativas.groupby('Categoria Traduzida').size() / df_cat.groupby('Categoria Traduzida').size()
    prop_negativas = prop_negativas.dropna().sort_values(ascending=False).reset_index()
    prop_negativas.columns = ['Categoria', 'Proporcao']
    prop_negativas['Nota Média'] = prop_negativas['Categoria'].map(media_notas)

    fig2 = px.bar(
        prop_negativas.head(10),
        x='Proporcao', y='Categoria', orientation='h',
        title='Top 10 Categorias com Maior Proporção Negativa',
        color_discrete_sequence=[COR_LARANJA],
        hover_data={'Proporcao': ':.2%', 'Nota Média': ':.2f'}
    )
    fig2.update_traces(text=prop_negativas['Proporcao'].head(10).apply(lambda x: f"{x:.2%}"), textposition='outside')
    fig2.update_layout(yaxis={'categoryorder': 'total ascending'})
    st.plotly_chart(fig2, use_container_width=True)