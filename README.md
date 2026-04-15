# Data Lakehouse PySpark

Projeto didático para demonstrar, em um único ambiente PySpark com JupyterLab, como operar tabelas Delta Lake e Apache Iceberg com comandos de `INSERT`, `UPDATE` e `DELETE`, além de documentar a solução com MkDocs e notebooks executáveis.

## Por que utilizar UV

Resolve o fluxo completo do projeto com menos fricção do que alternativas mais pesadas: instala a versão do Python, sincroniza dependências, executa comandos do projeto e facilita a reprodução do ambiente em máquinas diferentes. Em um projeto com notebooks, Spark e documentação estática, essa simplicidade reduz divergências entre setup local, notebook e CI.

## Escopo do projeto

- Um ambiente único com PySpark e JupyterLab.
- Um notebook para Delta Lake.
- Um notebook para Apache Iceberg.
- Um modelo relacional simples e realista com duas tabelas principais e duas tabelas de apoio: clientes, pedidos, produtos e itens de pedido.
- Uma base sintética pequena para tornar a reprodução trivial.
- Quatro páginas no MkDocs: contextualização, Apache Spark, Delta Lake e Apache Iceberg.

## Requisitos do ambiente

- Git
- Python 3.11.13.
- Java 17 (Spark utiliza).
- UV instalado localmente.

## Estrutura principal

```txt
data-lakehouse-pyspark/
├── README.md
├── pyproject.toml
├── mkdocs.yml
├── docs/
├── examples/
├── src/data_lakehouse_pyspark/
├── data/
└── .github/workflows/
```

## Instalação

1. Instale o UV, se ainda não existir.

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

2. Garanta que o Python 3.11 esteja disponível.

```bash
uv python install 3.11.13
```

3. Sincronize as dependências do projeto.

```bash
uv sync --all-extras
```

4. Abra o JupyterLab.

```bash
uv run jupyter lab
```

O projeto inclui uma configuração local em `.jupyter/jupyter_server_config.py` para funcionar também em ambientes de desenvolvimento com usuário root (como containers).

## Executando os notebooks

Os notebooks ficam em [examples](examples). Eles usam a biblioteca em `src/` e criam os dados localmente em um warehouse dentro de `data/`.

- [examples/delta_lake_notebook.ipynb](examples/delta_lake_notebook.ipynb)
- [examples/iceberg_notebook.ipynb](examples/iceberg_notebook.ipynb)

Para usar o kernel do projeto no JupyterLab, rode:

```bash
uv run python -m ipykernel install --user --name data-lakehouse-pyspark
```

## Publicando a documentação

Depois de ajustar o repositório no GitHub, publique o site com:

```bash
uv run mkdocs gh-deploy --force
```

Isso gera a versão estática da documentação e envia para o branch `gh-pages`.

## Arquivos de documentação

- [docs/index.md](docs/index.md): contextualização do trabalho.
- [docs/apache-spark.md](docs/apache-spark.md): explicação de PySpark.
- [docs/delta.md](docs/delta.md): explicação de Delta Lake.
- [docs/iceberg.md](docs/iceberg.md): explicação de Apache Iceberg.

## Notebooks e DDL

Cada notebook apresenta:

- modelo ER com Mermaid;
- DDL das tabelas;
- carga inicial da base sintética;
- exemplos de `INSERT`, `UPDATE` e `DELETE`;
- leitura final das tabelas após as alterações.

## Observações de execução

- O projeto usa uma base sintética para garantir reprodutibilidade.
- As operações Delta e Iceberg gravam em warehouses locais dentro de `data/`.
- Os diretórios gerados pelo Spark não são versionados.
