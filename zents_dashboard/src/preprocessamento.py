import pandas as pd
import numpy as np
import os

def gerar_dados_geograficos():
    """Processa os dados geográficos e salva no arquivo CSV"""
    print("🔄 Iniciando o processamento de dados geográficos...")

    # Carrega os dados brutos
    reviews = pd.read_csv("archive/olist_order_reviews_dataset.csv")
    customers = pd.read_csv("archive/olist_customers_dataset.csv")
    orders = pd.read_csv("archive/olist_orders_dataset.csv")
    sellers = pd.read_csv("archive/olist_order_items_dataset.csv").merge(
        pd.read_csv("archive/olist_sellers_dataset.csv"), on="seller_id", how="left"
    )

    # Junta os dados
    df = reviews.merge(orders, on="order_id", how="left") \
                .merge(customers, on="customer_id", how="left") \
                .merge(sellers[['order_id', 'seller_id', 'seller_state']], on="order_id", how="left")

    # Limpa valores ausentes críticos
    df = df[df['seller_state'].notna() & df['customer_state'].notna()]

    # Geração de colunas úteis
    df['sentimento'] = df['review_comment_message'].fillna("sem_comentario").apply(
        lambda x: "positivo" if any(p in x.lower() for p in ["ótimo", "excelente", "bom", "amei", "recomendo"])
        else ("negativo" if any(n in x.lower() for n in ["ruim", "pior", "péssimo", "demora", "não gostei"]) else "neutro")
    )

    df['categoria_review'] = df['review_score'].apply(
        lambda x: 'positiva' if x >= 4 else ('negativa' if x <= 2 else 'neutra'))
    df['mesmo_estado'] = df['customer_state'] == df['seller_state']
    df['categoria_mista'] = df.apply(
        lambda row: f"{row['categoria_review']}_{row['sentimento']}", axis=1)

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/dados_geograficos_preprocessados.csv", index=False)
    print("✅ Arquivo 'dados_geograficos_preprocessados.csv' gerado com sucesso!")

def gerar_notificacoes():
    """Cria notificações de clientes insatisfeitos"""
    print("🔄 Gerando notificações de clientes insatisfeitos...")
    df = pd.read_csv("data/dados_geograficos_preprocessados.csv")

    df_insatisfeitos = df[df['review_score'] <= 2].copy()
    df_insatisfeitos['mensagem_notificacao'] = (
        "Olá! Notamos que você teve uma experiência negativa. Podemos ajudar em algo?"
    )

    df_insatisfeitos[['order_id', 'mensagem_notificacao']].to_csv(
        "data/notificacoes_clientes_insatisfeitos.csv", index=False
    )
    print("✅ Arquivo 'notificacoes_clientes_insatisfeitos.csv' gerado com sucesso!")

# =============================================
# 🔄 Se quiser ativar o pré-processamento dinâmico no dashboard,
# basta descomentar as duas linhas abaixo:
    if __name__ == "__main__":
        gerar_dados_geograficos()
        gerar_notificacoes()
# =============================================
