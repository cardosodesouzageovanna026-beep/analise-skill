from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import pandas as pd


PASTA = Path(__file__).resolve().parent


def reais(valor, casas=2):
    numero = f"{valor:,.{casas}f}".replace(",", "_").replace(".", ",").replace("_", ".")
    return f"R$ {numero}"


def salvar_grafico(totais, titulo, arquivo, limite, periodo):
    fig, ax = plt.subplots(figsize=(8.5, 3.7), layout="constrained")
    barras = ax.barh(totais.index, totais, left=0, color="#246582", height=0.6)
    ax.invert_yaxis()
    ax.set_xlim(0, limite)
    ax.set_xticks(range(0, limite, 2500))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda valor, _: reais(valor, 0)))
    ax.bar_label(barras, labels=[reais(valor) for valor in totais], padding=6, fontsize=10)
    ax.set_title(titulo, loc="left", fontweight="bold", pad=28)
    ax.text(0, 1.025, periodo, transform=ax.transAxes, fontsize=10)
    ax.set_xlabel("Valor vendido em reais")
    ax.set_axisbelow(True)
    ax.grid(axis="x", color="#dce4e9")
    ax.spines[["top", "right"]].set_visible(False)
    fig.savefig(PASTA / arquivo, dpi=180)
    plt.close(fig)


def main():
    vendas = pd.read_csv(PASTA / "papelaria_limpa.csv", parse_dates=["data"])
    categorias = vendas.groupby("categoria")["valor_venda"].sum().sort_values(ascending=False)
    cidades = vendas.groupby("cidade")["valor_venda"].sum().sort_values(ascending=False)
    limite = max(2500, int(max(categorias.max(), cidades.max()) * 1.25) + 1)
    inicio = vendas["data"].min()
    fim = vendas["data"].max()
    periodo = f"{inicio:%d/%m/%Y} a {fim:%d/%m/%Y}  |  papelaria_limpa.csv"
    salvar_grafico(categorias, "Valor total vendido por categoria", "categorias.png", limite, periodo)
    salvar_grafico(cidades, "Valor total vendido por cidade", "cidades.png", limite, periodo)


if __name__ == "__main__":
    main()
