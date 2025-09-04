import streamlit as st
import pandas as pd
import plotly.express as px

def aba_vendedores():
    st.subheader("Análise de Vendedores por Estado")

    # Carregar dados
    df = pd.read_csv("data/dados_geograficos_preprocessados.csv")
    df['review_score'] = pd.to_numeric(df['review_score'], errors='coerce')
    df['categoria_review'] = df['review_score'].apply(
        lambda x: 'positiva' if x >= 4 else ('negativa' if x <= 2 else 'neutra'))
    df['mesmo_estado'] = df['customer_state'] == df['seller_state']
    df['categoria_mista'] = df.apply(
        lambda row: f"{row['categoria_review']}_{row['sentimento']}", axis=1)

    # Seleção dinâmica dos estados de vendedor e cliente
    estados_vendedor = sorted(df['seller_state'].unique())
    estados_cliente = sorted(df['customer_state'].unique())

    col1, col2 = st.columns(2)
    with col1:
        estado_vendedor = st.selectbox("Estado do Vendedor:", estados_vendedor, index=estados_vendedor.index('SP') if 'SP' in estados_vendedor else 0)
    with col2:
        estado_cliente = st.selectbox("Estado do Cliente:", estados_cliente, index=estados_cliente.index('CE') if 'CE' in estados_cliente else 0)

    # Filtra vendas conforme estados selecionados
    vendas = df[(df['seller_state'] == estado_vendedor) & (df['customer_state'] == estado_cliente)]

    # Métricas rápidas
    if vendas.empty:
        st.warning(f"Nenhuma venda encontrada de {estado_vendedor} para {estado_cliente}.")
        return

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Média das Avaliações", f"{vendas['review_score'].mean():.2f}")
    with col2:
        st.metric("Total de Vendas", vendas.shape[0])

    # Distribuição das notas
    dist_notas = vendas['review_score'].value_counts().sort_index().reset_index()
    dist_notas.columns = ['Nota', 'Quantidade']
    fig_dist = px.bar(
        dist_notas, x='Nota', y='Quantidade', 
        title=f'Distribuição das Notas - {estado_vendedor} → {estado_cliente}',
        labels={'Nota': 'Nota da Avaliação', 'Quantidade': 'Número de Vendas'},
        color='Quantidade', color_continuous_scale='Sunset'
    )
    st.plotly_chart(fig_dist, use_container_width=True)

    # Comparação entre vendedores
    st.markdown(f"### Comparação entre Vendedores ({estado_vendedor} → {estado_cliente})")

    vendedores_ids = vendas['seller_id'].unique()
    vendedores_opcoes = {f"Vendedor {i+1} ({v[:6]}...)": v for i, v in enumerate(vendedores_ids[:10])}

    selecionados = st.multiselect(
        "Selecione os vendedores:",
        list(vendedores_opcoes.keys()),
        default=list(vendedores_opcoes.keys())[:3]
    )

    def analisar_vendedor(id_vendedor):
        v = vendas[vendas['seller_id'] == id_vendedor]
        if v.empty:
            return None
        return {
            'Média': v['review_score'].mean(),
            'Qtd': len(v),
            'Positivas': (v['review_score'] >= 4).sum(),
            'Negativas': (v['review_score'] <= 2).sum()
        }

    dados = []
    for nome in selecionados:
        id_v = vendedores_opcoes[nome]
        r = analisar_vendedor(id_v)
        if r:
            r['Vendedor'] = nome
            dados.append(r)

    if dados:
        df_v = pd.DataFrame(dados)
        fig = px.bar(
            df_v, x='Vendedor', y='Média', color='Qtd', text='Média',
            title=f'Desempenho dos Vendedores em Vendas para {estado_cliente}'
        )
        fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(df_v.set_index('Vendedor'))
    else:
        st.warning("Nenhum vendedor selecionado ou com dados.")

