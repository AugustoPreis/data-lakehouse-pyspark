# Apache Iceberg

Apache Iceberg é um formato de tabela de nova geração pensado para grandes volumes de dados e evolução segura de esquemas. Ele separa os dados dos metadados e oferece recursos avançados de leitura e escrita, com foco em performance e governança.

## O que foi demonstrado

- criação de tabelas Iceberg com DDL;
- carga inicial da base sintética;
- `INSERT` de novos registros;
- `UPDATE` de registros existentes;
- `DELETE` de linhas específicas.

## Exemplo conceitual

No notebook Iceberg, o mesmo domínio comercial é reproduzido com um catálogo Iceberg local. O fluxo mostra que o Spark consegue aplicar DML diretamente sobre a tabela Iceberg usando SQL padrão.

## Por que usar Iceberg

Iceberg é uma boa escolha quando a organização quer flexibilidade de catálogo, evolução de esquema, particionamento oculto e uma base sólida para consultas analíticas em escala.
