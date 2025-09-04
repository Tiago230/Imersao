import streamlit as st
from PIL import Image

def aplicar_filtros(df_reviews):
    try:
        logo = Image.open("assets/zents_logo.png")
        st.image(logo, width=180)
    except:
        st.markdown("<h2>ZENTS</h2>", unsafe_allow_html=True)

    st.markdown("## 🎯 Filtros Interativos")
    st.markdown("---")

    min_date = df_reviews['review_creation_date'].min().date()
    max_date = df_reviews['review_creation_date'].max().date()

    date_range = st.date_input("📅 Período:", (min_date, max_date), format="DD/MM/YYYY")

    notas = sorted(df_reviews['review_score'].dropna().unique())
    notas_selecionadas = st.multiselect("📌 Notas:", options=notas, default=notas)

    sentimentos = df_reviews['sentimento'].dropna().unique()
    sentimentos_selecionados = st.multiselect("💬 Sentimentos:", options=sentimentos, default=sentimentos)

    df_filtrado = df_reviews[
        (df_reviews['review_score'].isin(notas_selecionadas)) &
        (df_reviews['sentimento'].isin(sentimentos_selecionados))
    ]

    if len(date_range) == 2:
        start_date, end_date = date_range
        df_filtrado = df_filtrado[
            (df_filtrado['review_creation_date'].dt.date >= start_date) &
            (df_filtrado['review_creation_date'].dt.date <= end_date)
        ]

    return df_filtrado
