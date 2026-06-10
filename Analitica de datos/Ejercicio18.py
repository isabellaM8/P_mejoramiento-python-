import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

data_path = Path(__file__).resolve().parent / "inventario.csv"
if not data_path.exists():
    raise FileNotFoundError(f"No se encontró el archivo: {data_path}")

df = pd.read_csv(data_path)

# 1. Valor total del inventario
print("TOTAL INVENTARIO:", (df["precio"] * df["stock"]).sum())

# 2. Stock menor a 10
print("\nSTOCK < 10:")
print(df[df["stock"] < 10])

# 3. Ordenar por precio
print("\nORDENADO POR PRECIO:")
print(df.sort_values("precio"))

# 4. Gráfico circular
df["categoria"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Categorías")
plt.ylabel("")
plt.show()