from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_PATH = BASE_DIR / "data" / "raw" / "sales.csv"
PROCESSED_PATH = BASE_DIR / "data" / "processed" / "sales_clean.csv"

def preparar_dados():
    df = pd.read_csv(RAW_PATH)

    print(df.head())
    print(df.shape)
    print(df.dtypes)

    df["data"] = pd.to_datetime(df["data"], errors="coerce")
    df["mes"] = df["data"].dt.to_period("M").astype(str)
    df["status"] = df["status"].str.strip().str.lower()
    df = df.drop_duplicates()
    df["receita"] = df["quantidade"] * df["preco_unitario"]

    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_PATH, index=False, decimal=",", sep=";")
    print("\n[Sucesso] O dado limpo foi salvo em data_processed!")

def load_data():
    return pd.read_csv(
        PROCESSED_PATH,
        sep=";",
        decimal=",",
        parse_dates=["data"],
    )

def pedidos_concluidos(df):
    return df[df["status"] == "concluido"].copy()

def receita_total(df):
    validos = pedidos_concluidos(df)
    return float(validos["receita"].sum())

def total_pedidos(df):
    return pedidos_concluidos(df)["pedido_id"].nunique()

def produtos_vendidos(df):
    return int(pedidos_concluidos(df)["quantidade"].sum())

def clientes_unicos(df):
    return pedidos_concluidos(df)["cliente_id"].nunique()

def ticket_medio(df):
    pedidos = total_pedidos(df)
    if pedidos == 0:
        return 0.0

    return receita_total(df) / pedidos

def taxa_cancelamento(df):
    total = df["pedido_id"].nunique()
    cancelados = df.loc[
        df["status"] == "cancelado", "pedido_id"
    ].nunique()

    return (cancelados / total * 100) if total else 0.0

def receita_por_mes(df):
    validos = pedidos_concluidos(df)
    return (
        validos.groupby("mes", as_index=False)["receita"]
        .sum()
        .sort_values("mes")
    )

def receita_media_por_cliente(df):
    clientes = clientes_unicos(df)
    if clientes == 0:
        return 0.0

    return receita_total(df) / clientes

def top_cidades(df):
    validos = pedidos_concluidos(df)
    return(
        validos.groupby("cidade", as_index=False)["receita"]
        .sum()
        .sort_values("receita", ascending=False)
        .head(5)
    )

if __name__ == "__main__":
    preparar_dados()