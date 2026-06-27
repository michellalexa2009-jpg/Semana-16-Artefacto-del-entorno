"""
generar_grafico.py

Crea un grafico para comunicar resultados.
Genera:
- resultados/grafico_produccion.png
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = BASE_DIR / "resultados"
RESUMEN_FILE = OUTPUT_DIR / "resumen_por_finca.csv"
GRAFICO_FILE = OUTPUT_DIR / "grafico_produccion.png"


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(RESUMEN_FILE)
    por_finca = df.groupby("finca")["total_produccion"].sum().sort_values(ascending=False)

    plt.figure(figsize=(10, 6))
    por_finca.plot(kind="bar")
    plt.title("Produccion total por finca")
    plt.xlabel("Finca")
    plt.ylabel("Produccion total")
    plt.tight_layout()
    plt.savefig(GRAFICO_FILE)
    print("Grafico generado en:", GRAFICO_FILE)


if __name__ == "__main__":
    main()
