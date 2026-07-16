# Sales Data Analysis

Projeto de análise exploratória de dados desenvolvido com Python, Pandas e Matplotlib.

O objetivo é simular uma análise comercial completa a partir de uma base fictícia de vendas, incluindo limpeza dos dados, cálculo de indicadores, criação de relatórios e geração de gráficos.

## Objetivo

Transformar dados brutos de vendas em informações úteis para análise de desempenho comercial.

O script realiza automaticamente:

* Leitura do arquivo CSV.
* Validação das colunas obrigatórias.
* Identificação de valores ausentes.
* Conversão de datas e valores numéricos.
* Remoção de registros duplicados.
* Remoção de vendas inválidas ou canceladas.
* Cálculo de indicadores comerciais.
* Agrupamento das vendas por vendedor, equipe, produto, mês e forma de pagamento.
* Exportação dos resultados em CSV.
* Geração de gráficos em PNG.

## Tecnologias utilizadas

* Python
* Pandas
* Matplotlib
* CSV
* Git

## Estrutura do projeto

```text
sales-data-analysis/
├── data/
│   └── sales.csv
├── outputs/
│   ├── cleaned_sales.csv
│   ├── indicators.csv
│   ├── sales_by_month.csv
│   ├── sales_by_month.png
│   ├── sales_by_payment.csv
│   ├── sales_by_payment.png
│   ├── sales_by_product.csv
│   ├── sales_by_product.png
│   ├── sales_by_seller.csv
│   ├── sales_by_seller.png
│   └── sales_by_team.csv
├── src/
│   └── analysis.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Base de dados

A base utilizada está localizada em:

```text
data/sales.csv
```

Ela contém dados fictícios de vendas com as seguintes colunas:

| Coluna           | Descrição                |
| ---------------- | ------------------------ |
| `sale_id`        | Identificador da venda   |
| `sale_date`      | Data da venda            |
| `seller`         | Nome do vendedor         |
| `team`           | Equipe responsável       |
| `product`        | Produto vendido          |
| `payment_method` | Forma de pagamento       |
| `sale_value`     | Valor da venda           |
| `customer_id`    | Identificador do cliente |
| `status`         | Situação da venda        |

A base contém erros propositais, como datas inválidas, registros duplicados, valores ausentes, vendas canceladas e valores negativos.

Esses registros são utilizados para demonstrar o processo de limpeza e preparação dos dados.

## Indicadores calculados

O projeto calcula:

* Quantidade de vendas válidas.
* Faturamento total.
* Ticket médio.
* Quantidade de clientes únicos.
* Vendedor com maior faturamento.
* Equipe com maior faturamento.
* Produto mais vendido.
* Produto com maior faturamento.
* Mês com maior faturamento.

## Relatórios gerados

Após a execução, o script gera:

```text
outputs/indicators.csv
outputs/cleaned_sales.csv
outputs/sales_by_seller.csv
outputs/sales_by_team.csv
outputs/sales_by_product.csv
outputs/sales_by_payment.csv
outputs/sales_by_month.csv
```

## Gráficos

### Faturamento por mês

![Faturamento por mês](outputs/sales_by_month.png)

### Faturamento por vendedor

![Faturamento por vendedor](outputs/sales_by_seller.png)

### Faturamento por produto

![Faturamento por produto](outputs/sales_by_product.png)

### Vendas por forma de pagamento

![Vendas por forma de pagamento](outputs/sales_by_payment.png)

## Como executar

### 1. Clonar o repositório

```bash
git clone https://github.com/joaopedromc-git/sales-data-analysis.git
```

### 2. Acessar a pasta

```bash
cd sales-data-analysis
```

### 3. Criar o ambiente virtual

No Windows:

```powershell
python -m venv .venv
```

### 4. Ativar o ambiente virtual

No PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instalar as dependências

```powershell
python -m pip install -r requirements.txt
```

### 6. Executar o projeto

```powershell
python src/analysis.py
```

Os relatórios e gráficos serão criados automaticamente na pasta:

```text
outputs/
```

## Processo da análise

O fluxo executado pelo script é:

```text
Arquivo CSV
    ↓
Validação das colunas
    ↓
Inspeção inicial
    ↓
Limpeza dos dados
    ↓
Remoção de registros inválidos
    ↓
Cálculo dos indicadores
    ↓
Criação das análises agrupadas
    ↓
Exportação dos relatórios
    ↓
Geração dos gráficos
```

## Principais conhecimentos aplicados

* Manipulação de dados com Pandas.
* Tratamento de valores nulos.
* Conversão de tipos de dados.
* Remoção de duplicidades.
* Agrupamento com `groupby`.
* Agregações com `count`, `sum`, `mean` e `nunique`.
* Organização de código em funções.
* Tratamento de erros.
* Exportação de arquivos CSV.
* Visualização de dados com Matplotlib.

## Melhorias futuras

* Utilizar dados provenientes de uma API pública.
* Armazenar os dados em PostgreSQL.
* Criar testes automatizados.
* Adicionar uma interface com Streamlit.
* Criar um dashboard no Metabase ou Power BI.
* Executar o projeto com Docker.
* Adicionar comparação de crescimento mensal.
* Criar análises de clientes recorrentes.

## Aviso

Todos os dados utilizados neste projeto são fictícios e foram criados exclusivamente para fins educacionais e de portfólio.
