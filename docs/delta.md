# Delta Lake

Delta Lake é um formato de tabela open source construído sobre arquivos Parquet e um log transacional. Ele adiciona confiabilidade ao data lake ao permitir operações ACID, evolução de esquema e comandos de alteração de dados com semântica previsível.

## O que foi demonstrado

- criação de tabelas Delta com DDL;
- carga inicial da base sintética;
- `INSERT` de novos registros;
- `UPDATE` de registros existentes;
- `DELETE` de linhas específicas.

## Exemplo conceitual

No notebook Delta, a tabela de pedidos recebe um novo pedido com `INSERT`, o status de um pedido existente é alterado com `UPDATE` e um item de pedido é removido com `DELETE`.

## Por que usar Delta

Delta é muito útil quando a operação exige simplicidade operacional, integração ampla com Spark e um modelo transacional fácil de explicar em ambientes acadêmicos ou corporativos.
