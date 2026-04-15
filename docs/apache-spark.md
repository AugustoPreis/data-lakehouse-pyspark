# Apache Spark com PySpark

Apache Spark é um motor distribuído de processamento de dados projetado para executar cargas em memória e em cluster. No contexto deste projeto, ele é usado pela interface PySpark, que permite escrever a lógica em Python sem perder o acesso aos recursos do ecossistema Spark.

## Conceitos usados aqui

- `SparkSession`: ponto de entrada para ler, escrever e executar SQL.
- DataFrame: estrutura tabular distribuída usada para manipulação dos dados.
- SQL Spark: camada declarativa para DDL e DML.
- Catálogos e extensões: necessários para habilitar Delta Lake e Iceberg.

## Por que Spark combina bem com lakehouse

Spark conversa naturalmente com formatos abertos de tabela. Isso é importante porque Delta e Iceberg não são bancos de dados tradicionais; eles organizam dados em arquivos, metadados e transações para que o Spark consiga consultar e alterar tabelas com segurança.

## Fluxo do projeto

1. O Spark é iniciado em modo local.
2. As extensões necessárias são carregadas.
3. A base sintética é convertida em DataFrames.
4. As tabelas são criadas por DDL.
5. Os comandos de escrita são executados com SQL.

## Resultado prático

O leitor consegue ver que o mesmo motor Spark suporta dois formatos de tabela diferentes apenas com mudanças na configuração e na forma de declaração das tabelas.
