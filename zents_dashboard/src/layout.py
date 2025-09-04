import streamlit as st

COR_LARANJA = "#FF6F17"
COR_ROXO = "#350866"
COR_FUNDO = "#F7F2FA"

def exibir_estilo():
    st.markdown(f"""
        <style>
            body {{ background-color: {COR_FUNDO}; }}
            .stApp {{ background-color: {COR_FUNDO}; }}
        </style>
    """, unsafe_allow_html=True)

def exibir_cabecalho():
    st.markdown(f"""
        <div style='text-align: center;'>
            <h1 style='color:{COR_ROXO}; margin-bottom: 0;'>Zents - Análise de Comentários</h1>
            <p style='color:{COR_LARANJA}; font-size: 18px;'>Dashboard com insights de clientes e sentimentos</p>
        </div>
    """, unsafe_allow_html=True)

def exibir_metricas(df):
    col_a, col_b, col_c, col_d, col_e, col_f = st.columns(6)
    col_a.metric("Total Comentários", len(df))
    col_b.metric("Comentário + Longo", df['comment_length'].max())
    col_c.metric("Positivos", (df['sentimento'] == 'positivo').sum())
    col_d.metric("Negativos", (df['sentimento'] == 'negativo').sum())
    col_e.metric("Data Inicial", df['review_creation_date'].min().date().strftime('%d/%m/%Y'))
    col_f.metric("Data Final", df['review_creation_date'].max().date().strftime('%d/%m/%Y'))
