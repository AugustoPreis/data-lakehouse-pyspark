# Contextualização do trabalho

Este projeto foi construído para demonstrar, em um cenário acessível e realista, como PySpark pode ser usado para trabalhar com duas tecnologias de tabela muito comuns em arquiteturas lakehouse: Delta Lake e Apache Iceberg.

O domínio escolhido foi uma operação comercial simples com duas tabelas principais e duas tabelas de apoio:

- clientes;
- pedidos.

As tabelas de apoio são:

- produtos;
- itens de pedido.

O objetivo é mostrar um fluxo completo: definição do modelo ER, criação das tabelas com DDL, carga inicial com base sintética e execução de comandos de escrita com `INSERT`, `UPDATE` e `DELETE` em Delta e Iceberg.

## Modelo ER

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    ORDERS ||--o{ ORDER_ITEMS : contains
    PRODUCTS ||--o{ ORDER_ITEMS : referenced_by

    CUSTOMERS {
        int customer_id PK
        string full_name
        string email
        string city
        date created_at
    }

    PRODUCTS {
        int product_id PK
        string product_name
        string category
        decimal unit_price
    }

    ORDERS {
        int order_id PK
        int customer_id FK
        date order_date
        string status
        decimal total_amount
    }

    ORDER_ITEMS {
        int order_item_id PK
        int order_id FK
        int product_id FK
        int quantity
        decimal unit_price
        decimal line_amount
    }
```

## Fonte de dados

A fonte de dados usada é sintética. Ela foi escolhida para permitir reprodução rápida, sem depender de API externa, download de arquivo ou credenciais adicionais.

## O que cada notebook cobre

- Notebook Delta: `examples/delta_lake.ipynb`
- Notebook Iceberg: `examples/iceberg.ipynb`

Cada notebook apresenta a mesma base lógica e muda apenas o formato de tabela e a configuração da sessão Spark. Os notebooks mais longos foram mantidos como material complementar.
