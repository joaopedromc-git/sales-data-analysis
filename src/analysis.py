from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


# Pasta principal do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

# Arquivo de entrada
DATA_FILE = BASE_DIR / "data" / "sales.csv"

# Pasta de saída
OUTPUT_DIR = BASE_DIR / "outputs"

# Colunas que obrigatoriamente devem existir no CSV
REQUIRED_COLUMNS = [
    "sale_id",
    "sale_date",
    "seller",
    "team",
    "product",
    "payment_method",
    "sale_value",
    "customer_id",
    "status",
]

# Colunas de texto que serão padronizadas
TEXT_COLUMNS = [
    "seller",
    "team",
    "product",
    "payment_method",
    "status",
]


def load_data(file_path: Path) -> pd.DataFrame:
    """Carrega o arquivo CSV."""

    if not file_path.exists():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {file_path}"
        )

    try:
        dataframe = pd.read_csv(file_path)

    except pd.errors.EmptyDataError as error:
        raise ValueError(
            "O arquivo CSV está vazio."
        ) from error

    except pd.errors.ParserError as error:
        raise ValueError(
            "O arquivo CSV está malformado."
        ) from error

    return dataframe


def validate_columns(dataframe: pd.DataFrame) -> None:
    """Verifica se todas as colunas obrigatórias existem."""

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in dataframe.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Colunas obrigatórias ausentes: {missing_columns}"
        )


def inspect_data(dataframe: pd.DataFrame) -> None:
    """Exibe informações iniciais sobre os dados."""

    print("\n" + "=" * 50)
    print("INSPEÇÃO INICIAL DOS DADOS")
    print("=" * 50)

    print(f"\nQuantidade de linhas: {dataframe.shape[0]}")
    print(f"Quantidade de colunas: {dataframe.shape[1]}")

    print("\nValores nulos por coluna:")
    print(dataframe.isna().sum())

    duplicated_rows = int(
        dataframe.duplicated().sum()
    )

    duplicated_sale_ids = int(
        dataframe["sale_id"]
        .duplicated(keep=False)
        .sum()
    )

    print(
        f"\nLinhas completamente duplicadas: "
        f"{duplicated_rows}"
    )

    print(
        f"Registros com sale_id duplicado: "
        f"{duplicated_sale_ids}"
    )


def clean_data(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Limpa e prepara os dados para análise."""

    cleaned_data = dataframe.copy()
    initial_records = len(cleaned_data)

    print("\n" + "=" * 50)
    print("LIMPEZA DOS DADOS")
    print("=" * 50)

    # Remove espaços extras dos textos
    for column in TEXT_COLUMNS:
        cleaned_data[column] = (
            cleaned_data[column]
            .astype("string")
            .str.strip()
        )

    # Converte as datas
    cleaned_data["sale_date"] = pd.to_datetime(
        cleaned_data["sale_date"],
        errors="coerce",
    )

    # Converte valores e identificadores
    numeric_columns = [
        "sale_id",
        "sale_value",
        "customer_id",
    ]

    for column in numeric_columns:
        cleaned_data[column] = pd.to_numeric(
            cleaned_data[column],
            errors="coerce",
        )

    # Registra os problemas encontrados
    invalid_dates = int(
        cleaned_data["sale_date"].isna().sum()
    )

    invalid_values = int(
        cleaned_data["sale_value"].isna().sum()
    )

    duplicated_rows = int(
        cleaned_data.duplicated().sum()
    )

    # Remove linhas completamente duplicadas
    cleaned_data = cleaned_data.drop_duplicates()

    duplicated_sale_ids = int(
        cleaned_data["sale_id"]
        .duplicated(keep="first")
        .sum()
    )

    # Mantém apenas uma linha para cada venda
    cleaned_data = cleaned_data.drop_duplicates(
        subset=["sale_id"],
        keep="first",
    )

    negative_values = int(
        (cleaned_data["sale_value"] < 0).sum()
    )

    # Remove registros sem dados essenciais
    cleaned_data = cleaned_data.dropna(
        subset=REQUIRED_COLUMNS
    )

    # Remove registros com campos de texto vazios
    non_empty_text = (
        cleaned_data[TEXT_COLUMNS]
        .ne("")
        .all(axis=1)
    )

    cleaned_data = cleaned_data[
        non_empty_text
    ]

    # Remove vendas sem valor positivo
    cleaned_data = cleaned_data[
        cleaned_data["sale_value"] > 0
    ]

    # Mantém apenas vendas concluídas
    completed_status = (
        cleaned_data["status"]
        .str.lower()
        .eq("completed")
    )

    removed_by_status = int(
        (~completed_status).sum()
    )

    cleaned_data = cleaned_data[
        completed_status
    ]

    # Converte os identificadores para números inteiros
    cleaned_data["sale_id"] = (
        cleaned_data["sale_id"]
        .astype("int64")
    )

    cleaned_data["customer_id"] = (
        cleaned_data["customer_id"]
        .astype("int64")
    )

    # Ordena os registros pela data
    cleaned_data = cleaned_data.sort_values(
        by="sale_date"
    )

    cleaned_data = cleaned_data.reset_index(
        drop=True
    )

    final_records = len(cleaned_data)
    removed_records = initial_records - final_records

    print(f"\nRegistros antes da limpeza: {initial_records}")
    print(f"Linhas duplicadas: {duplicated_rows}")
    print(f"IDs de venda duplicados: {duplicated_sale_ids}")
    print(f"Datas inválidas: {invalid_dates}")
    print(f"Valores inválidos ou vazios: {invalid_values}")
    print(f"Valores negativos: {negative_values}")
    print(f"Vendas não concluídas: {removed_by_status}")
    print(f"Registros removidos: {removed_records}")
    print(f"Vendas válidas restantes: {final_records}")

    return cleaned_data


def show_cleaned_data(dataframe: pd.DataFrame) -> None:
    """Exibe uma amostra dos dados limpos."""

    print("\n" + "=" * 50)
    print("AMOSTRA DOS DADOS LIMPOS")
    print("=" * 50)

    print(
        dataframe.head(10).to_string(
            index=False
        )
    )

    print("\nTipos das colunas após a limpeza:")
    print(dataframe.dtypes)


def calculate_indicators(
    dataframe: pd.DataFrame,
) -> dict[str, object]:
    """Calcula os principais indicadores comerciais."""

    if dataframe.empty:
        raise ValueError(
            "Não existem vendas válidas para calcular "
            "os indicadores."
        )

    revenue_by_seller = (
        dataframe
        .groupby("seller")["sale_value"]
        .sum()
        .sort_values(ascending=False)
    )

    revenue_by_team = (
        dataframe
        .groupby("team")["sale_value"]
        .sum()
        .sort_values(ascending=False)
    )

    sales_by_product = (
        dataframe
        .groupby("product")["sale_id"]
        .count()
        .sort_values(ascending=False)
    )

    revenue_by_product = (
        dataframe
        .groupby("product")["sale_value"]
        .sum()
        .sort_values(ascending=False)
    )

    revenue_by_month = (
        dataframe
        .assign(
            month=(
                dataframe["sale_date"]
                .dt.to_period("M")
                .astype(str)
            )
        )
        .groupby("month")["sale_value"]
        .sum()
        .sort_values(ascending=False)
    )

    return {
        "total_sales": int(len(dataframe)),
        "total_revenue": round(
            float(dataframe["sale_value"].sum()),
            2,
        ),
        "average_ticket": round(
            float(dataframe["sale_value"].mean()),
            2,
        ),
        "unique_customers": int(
            dataframe["customer_id"].nunique()
        ),
        "top_seller": str(
            revenue_by_seller.index[0]
        ),
        "top_seller_revenue": round(
            float(revenue_by_seller.iloc[0]),
            2,
        ),
        "top_team": str(
            revenue_by_team.index[0]
        ),
        "top_team_revenue": round(
            float(revenue_by_team.iloc[0]),
            2,
        ),
        "top_product_sales": str(
            sales_by_product.index[0]
        ),
        "top_product_sales_quantity": int(
            sales_by_product.iloc[0]
        ),
        "top_product_revenue": str(
            revenue_by_product.index[0]
        ),
        "top_product_revenue_value": round(
            float(revenue_by_product.iloc[0]),
            2,
        ),
        "top_month": str(
            revenue_by_month.index[0]
        ),
        "top_month_revenue": round(
            float(revenue_by_month.iloc[0]),
            2,
        ),
    }


def create_analysis_tables(
    dataframe: pd.DataFrame,
) -> dict[str, pd.DataFrame]:
    """Cria tabelas agrupadas para análise das vendas."""

    sales_by_seller = (
        dataframe
        .groupby("seller", as_index=False)
        .agg(
            total_sales=("sale_id", "count"),
            revenue=("sale_value", "sum"),
            average_ticket=("sale_value", "mean"),
            unique_customers=("customer_id", "nunique"),
        )
        .sort_values(
            "revenue",
            ascending=False,
        )
        .reset_index(drop=True)
    )

    sales_by_team = (
        dataframe
        .groupby("team", as_index=False)
        .agg(
            total_sales=("sale_id", "count"),
            revenue=("sale_value", "sum"),
            average_ticket=("sale_value", "mean"),
            unique_customers=("customer_id", "nunique"),
        )
        .sort_values(
            "revenue",
            ascending=False,
        )
        .reset_index(drop=True)
    )

    sales_by_product = (
        dataframe
        .groupby("product", as_index=False)
        .agg(
            total_sales=("sale_id", "count"),
            revenue=("sale_value", "sum"),
            average_ticket=("sale_value", "mean"),
            unique_customers=("customer_id", "nunique"),
        )
        .sort_values(
            "revenue",
            ascending=False,
        )
        .reset_index(drop=True)
    )

    sales_by_payment = (
        dataframe
        .groupby("payment_method", as_index=False)
        .agg(
            total_sales=("sale_id", "count"),
            revenue=("sale_value", "sum"),
            average_ticket=("sale_value", "mean"),
        )
        .sort_values(
            "total_sales",
            ascending=False,
        )
        .reset_index(drop=True)
    )

    sales_by_month = (
        dataframe
        .assign(
            month=(
                dataframe["sale_date"]
                .dt.to_period("M")
                .astype(str)
            )
        )
        .groupby("month", as_index=False)
        .agg(
            total_sales=("sale_id", "count"),
            revenue=("sale_value", "sum"),
            average_ticket=("sale_value", "mean"),
            unique_customers=("customer_id", "nunique"),
        )
        .sort_values("month")
        .reset_index(drop=True)
    )

    return {
        "sales_by_seller": sales_by_seller,
        "sales_by_team": sales_by_team,
        "sales_by_product": sales_by_product,
        "sales_by_payment": sales_by_payment,
        "sales_by_month": sales_by_month,
    }


def round_analysis_values(
    analysis_tables: dict[str, pd.DataFrame],
) -> None:
    """Arredonda os valores monetários das tabelas."""

    for table in analysis_tables.values():
        if "revenue" in table.columns:
            table["revenue"] = (
                table["revenue"].round(2)
            )

        if "average_ticket" in table.columns:
            table["average_ticket"] = (
                table["average_ticket"].round(2)
            )


def export_results(
    cleaned_sales: pd.DataFrame,
    indicators: dict[str, object],
    analysis_tables: dict[str, pd.DataFrame],
    output_dir: Path,
) -> None:
    """Exporta indicadores, análises e dados limpos."""

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    indicators_dataframe = pd.DataFrame(
        [indicators]
    )

    indicators_dataframe.to_csv(
        output_dir / "indicators.csv",
        index=False,
        encoding="utf-8-sig",
    )

    cleaned_sales_export = cleaned_sales.copy()

    cleaned_sales_export["sale_date"] = (
        cleaned_sales_export["sale_date"]
        .dt.strftime("%Y-%m-%d")
    )

    cleaned_sales_export.to_csv(
        output_dir / "cleaned_sales.csv",
        index=False,
        encoding="utf-8-sig",
    )

    for table_name, table in analysis_tables.items():
        table.to_csv(
            output_dir / f"{table_name}.csv",
            index=False,
            encoding="utf-8-sig",
        )


def generate_charts(
    analysis_tables: dict[str, pd.DataFrame],
    output_dir: Path,
) -> None:
    """Gera e salva os gráficos das análises."""

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    sales_by_month = analysis_tables[
        "sales_by_month"
    ]

    plt.figure(figsize=(9, 5))

    plt.bar(
        sales_by_month["month"],
        sales_by_month["revenue"],
    )

    plt.title("Faturamento por mês")
    plt.xlabel("Mês")
    plt.ylabel("Faturamento")
    plt.tight_layout()

    plt.savefig(
        output_dir / "sales_by_month.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()

    sales_by_seller = analysis_tables[
        "sales_by_seller"
    ]

    plt.figure(figsize=(9, 5))

    plt.barh(
        sales_by_seller["seller"],
        sales_by_seller["revenue"],
    )

    plt.title("Faturamento por vendedor")
    plt.xlabel("Faturamento")
    plt.ylabel("Vendedor")

    plt.gca().invert_yaxis()
    plt.tight_layout()

    plt.savefig(
        output_dir / "sales_by_seller.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()

    sales_by_product = analysis_tables[
        "sales_by_product"
    ]

    plt.figure(figsize=(10, 6))

    plt.barh(
        sales_by_product["product"],
        sales_by_product["revenue"],
    )

    plt.title("Faturamento por produto")
    plt.xlabel("Faturamento")
    plt.ylabel("Produto")

    plt.gca().invert_yaxis()
    plt.tight_layout()

    plt.savefig(
        output_dir / "sales_by_product.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()

    sales_by_payment = analysis_tables[
        "sales_by_payment"
    ]

    plt.figure(figsize=(9, 5))

    plt.bar(
        sales_by_payment["payment_method"],
        sales_by_payment["total_sales"],
    )

    plt.title("Vendas por forma de pagamento")
    plt.xlabel("Forma de pagamento")
    plt.ylabel("Quantidade de vendas")
    plt.xticks(rotation=20)
    plt.tight_layout()

    plt.savefig(
        output_dir / "sales_by_payment.png",
        dpi=300,
        bbox_inches="tight",
    )

    plt.close()

    print("Gráficos gerados com sucesso.")


def show_analysis_tables(
    analysis_tables: dict[str, pd.DataFrame],
) -> None:
    """Exibe as principais tabelas no terminal."""

    print("\n" + "=" * 50)
    print("ANÁLISE POR VENDEDOR")
    print("=" * 50)

    print(
        analysis_tables["sales_by_seller"]
        .to_string(index=False)
    )

    print("\n" + "=" * 50)
    print("ANÁLISE POR MÊS")
    print("=" * 50)

    print(
        analysis_tables["sales_by_month"]
        .to_string(index=False)
    )


def format_currency(value: float) -> str:
    """Formata um valor como moeda brasileira."""

    formatted_value = (
        f"{value:,.2f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

    return f"R$ {formatted_value}"


def show_indicators(
    indicators: dict[str, object],
) -> None:
    """Exibe os indicadores no terminal."""

    print("\n" + "=" * 50)
    print("INDICADORES COMERCIAIS")
    print("=" * 50)

    print(
        f"\nTotal de vendas: "
        f"{indicators['total_sales']}"
    )

    print(
        f"Faturamento total: "
        f"{format_currency(float(indicators['total_revenue']))}"
    )

    print(
        f"Ticket médio: "
        f"{format_currency(float(indicators['average_ticket']))}"
    )

    print(
        f"Clientes únicos: "
        f"{indicators['unique_customers']}"
    )

    print(
        f"\nMelhor vendedor: "
        f"{indicators['top_seller']}"
    )

    print(
        f"Faturamento do melhor vendedor: "
        f"{format_currency(float(indicators['top_seller_revenue']))}"
    )

    print(
        f"\nMelhor equipe: "
        f"{indicators['top_team']}"
    )

    print(
        f"Faturamento da melhor equipe: "
        f"{format_currency(float(indicators['top_team_revenue']))}"
    )

    print(
        f"\nProduto mais vendido: "
        f"{indicators['top_product_sales']}"
    )

    print(
        f"Quantidade vendida: "
        f"{indicators['top_product_sales_quantity']}"
    )

    print(
        f"\nProduto com maior faturamento: "
        f"{indicators['top_product_revenue']}"
    )

    print(
        f"Faturamento do produto: "
        f"{format_currency(float(indicators['top_product_revenue_value']))}"
    )

    print(
        f"\nMelhor mês: "
        f"{indicators['top_month']}"
    )

    print(
        f"Faturamento do melhor mês: "
        f"{format_currency(float(indicators['top_month_revenue']))}"
    )


def main() -> None:
    """Executa o fluxo principal da análise."""

    print("Iniciando análise de vendas...")

    try:
        sales = load_data(DATA_FILE)

        validate_columns(sales)

        print(f"Arquivo carregado: {DATA_FILE}")
        print("Estrutura validada com sucesso.")

        inspect_data(sales)

        cleaned_sales = clean_data(sales)

        show_cleaned_data(cleaned_sales)

        indicators = calculate_indicators(
            cleaned_sales
        )

        show_indicators(indicators)

        analysis_tables = create_analysis_tables(
            cleaned_sales
        )

        round_analysis_values(
            analysis_tables
        )

        show_analysis_tables(
            analysis_tables
        )

        export_results(
            cleaned_sales=cleaned_sales,
            indicators=indicators,
            analysis_tables=analysis_tables,
            output_dir=OUTPUT_DIR,
        )

        generate_charts(
            analysis_tables=analysis_tables,
            output_dir=OUTPUT_DIR,
        )

        print(
            f"\nArquivos exportados para: "
            f"{OUTPUT_DIR}"
        )

        print("\nAnálise concluída com sucesso.")

    except (FileNotFoundError, ValueError) as error:
        print(f"\nERRO: {error}")

    except PermissionError:
        print(
            "\nERRO: Sem permissão para acessar "
            "ou criar os arquivos."
        )

    except Exception as error:
        print(f"\nERRO INESPERADO: {error}")


if __name__ == "__main__":
    main()