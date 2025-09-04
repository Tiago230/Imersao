import streamlit as st
st.set_page_config(page_title="Dashboard Zents", layout="wide")
from src.loader import carregar_dados
from src.filtros import aplicar_filtros
from src.layout import exibir_estilo, exibir_cabecalho, exibir_metricas
from src.visoes import aba_visao_geral, aba_comentarios, aba_topicos, aba_notificacoes, aba_categorias
from src.geografia import aba_geografica
from src.vendedores import aba_vendedores

# ===============================================
# 🔄 Pré-processamento dinâmico (opcional)
from src.preprocessamento import gerar_dados_geograficos, gerar_notificacoes
if 'dados_processados' not in st.session_state:
    gerar_dados_geograficos()
    gerar_notificacoes()
    st.session_state.dados_processados = True
# ===============================================

# Estilo
exibir_estilo()


# Dados
dfs = carregar_dados()
df_reviews, df_notificacoes = dfs['reviews'], dfs['notificacoes']

# Filtros
with st.sidebar:
    df_filtrado = aplicar_filtros(df_reviews)

# Layout principal
exibir_cabecalho()
exibir_metricas(df_reviews)

abas = st.tabs([
    "📊 Visão Geral",
    "💬 Comentários",
    "📌 Tópicos Frequentes",
    "📨 Notificações",
    "📦 Categorias de Produtos",
    "📍 Análise Geográfica",
    "📉 Análise de Vendedores"
])

with abas[0]: aba_visao_geral(df_filtrado)
with abas[1]: aba_comentarios(df_filtrado)
with abas[2]: aba_topicos(df_filtrado)
with abas[3]: aba_notificacoes(df_notificacoes)
with abas[4]: aba_categorias(df_reviews)
with abas[5]: aba_geografica()
with abas[6]: aba_vendedores()