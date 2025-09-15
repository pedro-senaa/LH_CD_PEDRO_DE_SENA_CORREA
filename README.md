# Desafio Indicium IMDB
Neste projeto, foi realizado o estudo da base de dados fornecida como parte do Processo Seletivo Lighthouse realizado pela [Indicium](https://indicium.ai/pt-br). 

## Como rodar

### Pré-requisitos
- Ter python >= 3.10 e pip instalados

Com o repositório clonado e ambiente virtual criado, basta instalar as dependências:

```
pip install -r requirements.txt
```

### Rodando

1. Análise dos dados (`main.ipynb`)

    Com seu interpretador favorito de arquivos jupyter ([recomendo a extensão do vscode](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)), abrir o arquivo, rodar as células e acompanhar a leitura.

2. Criação do modelo (`model.py`)

    O modelo já foi criado em `model.pkl`, assim que não há necessidade de rodar o arquivo de novo.




## Disposição do projeto
O projeto está disposto da seguinte forma:

### 📁 databases

Dentro desta pasta estão as bases de dados utilizadas para o estudo:
- `desafio_indicium_imdb.csv`, fornecida inicialmente;
- `languages.csv`
- `movies.csv`

### 📄 main.ipynb

Pasta principal na extensão Jupyter Notebook. É a pasta principal deste projeto. Basta abri com qualquer interpretador da extensão .ipynb, rodar tudo, e acompanhar a leitura da mesma.

### 📄 model.py

Arquivo python utilizado para criação do modelo requisitado pelo Processo Seletivo. 

### 📄 model.pkl

Arquivo na extensão .pkl do modelo, como requisitado.

### 📄 final_df.pkl

Arquivo na extensão .pkl da versão final do df obtido entre os arquivos da pasta databases

### 📄 requirements.txt

Arquivo com todas as dependências do projeto


