"""
Controle de validade com pandas — projeto de portfólio (dados fictícios).

Lê um estoque simulado, calcula quantos dias faltam para cada lote vencer,
classifica o risco e gera uma lista de alertas priorizada.

Uso:
    python analise_validade.py
"""

from datetime import date

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

DATA_REFERENCIA = date(2026, 12, 17)  # troque por date.today() no uso real
ARQUIVO_ENTRADA = "dados_ficticios_estoque.csv"
ARQUIVO_ALERTAS = "alertas_validade.csv"
ARQUIVO_GRAFICO = "valor_em_risco_por_categoria.png"


def classificar(dias: int) -> str:
    # Faixas pensadas para medicamentos: a ação (troca/devolução ao
    # fornecedor, remanejamento) precisa começar meses antes do vencimento.
    if dias < 0:
        return "Vencido"
    if dias <= 30:
        return "Crítico (0-30 dias)"
    if dias <= 90:
        return "Atenção (31-90 dias)"
    if dias <= 180:
        return "Observar (91-180 dias)"
    return "OK (>180 dias)"


def main() -> None:
    df = pd.read_csv(ARQUIVO_ENTRADA, parse_dates=["data_validade"])

    df["dias_para_vencer"] = (
        df["data_validade"].dt.date.apply(lambda d: (d - DATA_REFERENCIA).days)
    )
    df["faixa_risco"] = df["dias_para_vencer"].apply(classificar)
    df["valor_estoque"] = (df["quantidade"] * df["custo_unitario"]).round(2)

    ordem = [
        "Vencido",
        "Crítico (0-30 dias)",
        "Atenção (31-90 dias)",
        "Observar (91-180 dias)",
        "OK (>180 dias)",
    ]
    resumo = (
        df.groupby("faixa_risco")
        .agg(lotes=("lote", "count"), unidades=("quantidade", "sum"),
             valor=("valor_estoque", "sum"))
        .reindex(ordem)
        .fillna(0)
    )

    print(f"Data de referência: {DATA_REFERENCIA:%d/%m/%Y}")
    print(f"Lotes analisados: {len(df)}\n")
    print("Resumo por faixa de risco")
    print(resumo.to_string(float_format=lambda v: f"{v:,.2f}"))

    criticos = df[df["dias_para_vencer"] <= 90].sort_values("dias_para_vencer")
    print(f"\nLotes vencidos ou vencendo em até 90 dias: {len(criticos)}")
    print(f"Valor em risco (vencidos + até 90 dias): R$ {criticos['valor_estoque'].sum():,.2f}")

    print("\nCategorias com mais lotes críticos")
    print(criticos.groupby("categoria").size().sort_values(ascending=False).to_string())

    print("\n10 lotes mais urgentes")
    colunas = ["produto", "categoria", "lote", "data_validade",
               "dias_para_vencer", "quantidade", "faixa_risco"]
    print(criticos[colunas].head(10).to_string(index=False))

    criticos.to_csv(ARQUIVO_ALERTAS, index=False, encoding="utf-8")
    print(f"\nAlertas salvos em {ARQUIVO_ALERTAS}")

    # Gráfico: onde está o dinheiro em risco (vencidos + até 90 dias)
    risco_categoria = (
        criticos.groupby("categoria")["valor_estoque"].sum().sort_values()
    )
    fig, ax = plt.subplots(figsize=(8, 4.5))
    barras = ax.barh(risco_categoria.index, risco_categoria.values, color="#c0392b")
    ax.bar_label(barras, labels=[f"R$ {v:,.2f}" for v in risco_categoria.values],
                 padding=6)
    ax.set_xlabel("Valor em risco (R$)")
    ax.set_title("Valor em risco por categoria\n(lotes vencidos ou vencendo em até 90 dias — dados fictícios)")
    ax.set_xlim(0, risco_categoria.max() * 1.25)
    fig.tight_layout()
    fig.savefig(ARQUIVO_GRAFICO, dpi=150)
    print(f"Gráfico salvo em {ARQUIVO_GRAFICO}")


if __name__ == "__main__":
    main()
