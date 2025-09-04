import pandas as pd
import streamlit as st

@st.cache_data
def carregar_dados():
    df_reviews = pd.read_csv("data/dados_com_sentimento.csv")
    df_reviews['review_creation_date'] = pd.to_datetime(df_reviews['review_creation_date'])
    df_reviews['comment_length'] = df_reviews['review_comment_message'].astype(str).apply(len)
    df_reviews['comment_clean'] = df_reviews['review_comment_message'].astype(str).str.lower()  

    items = pd.read_csv("archive/olist_order_items_dataset.csv")[['order_id', 'product_id']]
    products = pd.read_csv("archive/olist_products_dataset.csv")[['product_id', 'product_category_name']]
    df_cat = items.merge(products, on='product_id', how='left')
    df_cat = df_cat.rename(columns={"product_category_name": "Categoria Traduzida"})

    # Merge com df_reviews
    df_reviews = df_reviews.merge(df_cat[['order_id', 'Categoria Traduzida']], on='order_id', how='left')

    df_notificacoes = pd.read_csv("data/notificacoes_clientes_insatisfeitos.csv")

    return {
        "reviews": df_reviews,
        "notificacoes": df_notificacoes
    }
