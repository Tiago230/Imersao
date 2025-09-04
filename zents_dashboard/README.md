# 📄 Documentação Inicial do Projeto

## 🎯 Objetivo do Projeto

Este projeto tem como objetivo principal realizar uma **análise de sentimentos** com base nos comentários deixados por clientes sobre suas experiências de compra na plataforma da Olist. A partir da análise textual dos feedbacks, busca-se:

- Classificar os sentimentos dos comentários (positivos, neutros ou negativos);
- Identificar padrões de insatisfação e satisfação;
- Cruzar essas análises com outras variáveis (produto, estado, entrega, etc.) para gerar **insights relevantes para o negócio**.

## ✅ Justificativa da Escolha do Dataset

O dataset "**Brazilian E-Commerce Public Dataset by Olist**", disponível no Kaggle, foi escolhido por reunir dados reais e ricos de uma operação de e-commerce no Brasil. Ele é ideal para projetos de análise de sentimentos porque:

- Contém uma grande quantidade de avaliações de clientes (`review_comment_message`), que são essenciais para NLP;
- Permite cruzar os sentimentos com diversas dimensões: produto, vendedor, frete, localização, prazo de entrega, etc.;
- É um dataset público, bem estruturado e amplamente utilizado na comunidade de ciência de dados;
- Possui um volume suficiente para aplicar técnicas robustas de processamento de linguagem natural (NLP).

## 📦 Arquivos do Dataset Utilizados

| Arquivo                         | Descrição                                                              |
|--------------------------------|------------------------------------------------------------------------|
| olist_order_reviews_dataset.csv| Avaliações de pedidos, com pontuação (1 a 5 estrelas) e comentários    |
| olist_orders_dataset.csv       | Informações gerais sobre o pedido (status, datas de entrega, etc.)    |
| olist_order_items_dataset.csv  | Detalhes de cada item dentro dos pedidos                              |
| olist_products_dataset.csv     | Dados dos produtos vendidos                                           |
| olist_customers_dataset.csv    | Informações dos clientes (cidade, estado, etc.)                       |
| olist_sellers_dataset.csv      | Informações dos vendedores (localização)                              |

## 🧱 Descrição das Features Relevantes

### 📄 olist_order_reviews_dataset.csv

| Coluna                    | Descrição                                                                 |
|--------------------------|---------------------------------------------------------------------------|
| `review_id`              | Identificador único da avaliação                                          |
| `order_id`               | ID do pedido relacionado à avaliação                                      |
| `review_score`           | Nota dada pelo cliente (1 a 5 estrelas)                                   |
| `review_comment_title`   | Título do comentário (muitas vezes ausente)                               |
| `review_comment_message` | Texto do comentário deixado pelo cliente (objeto da análise de sentimento)|
| `review_creation_date`   | Data em que o comentário foi escrito                                      |
| `review_answer_timestamp`| Data em que a avaliação foi registrada no sistema                         |

### 📦 Outras Tabelas de Apoio

#### olist_orders_dataset.csv

| Coluna                        | Descrição                                           |
|------------------------------|-----------------------------------------------------|
| `order_id`                   | Identificador do pedido                            |
| `customer_id`                | Cliente responsável pelo pedido                    |
| `order_status`               | Status do pedido (delivered, shipped, etc.)        |
| `order_delivered_customer_date` | Data de entrega ao cliente                     |
| `order_estimated_delivery_date`| Data estimada de entrega                         |

#### olist_customers_dataset.csv

| Coluna         | Descrição                  |
|----------------|----------------------------|
| `customer_id`  | ID do cliente              |
| `customer_city`| Cidade do cliente          |
| `customer_state`| Estado (UF) do cliente    |

## 🧾 Entidades Envolvidas

| Entidade   | Descrição                                                       |
|------------|-----------------------------------------------------------------|
| Cliente    | Pessoa que fez a compra e deixou o comentário                   |
| Pedido     | Conjunto de produtos comprados por um cliente                   |
| Produto    | Item comprado pelo cliente                                      |
| Vendedor   | Pessoa ou empresa que vendeu o produto                          |
| Comentário | Texto deixado pelo cliente após a compra (usado na análise)     |

---