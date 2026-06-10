import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Cargar archivo desde la misma carpeta del script
data_path = Path(__file__).resolve().parent / "ventas_mensuales.csv"
if not data_path.exists():
    raise FileNotFoundError(f"No se encontró el archivo: {data_path}")

df = pd.read_csv(data_path)

# 1. Total, máximo, mínimo y promedio
print("TOTAL VENTAS:", df["ventas"].sum())
print("VENTA MÁS ALTA:", df["ventas"].max())
print("VENTA MÁS BAJA:", df["ventas"].min())
print("PROMEDIO:", df["ventas"].mean())

# 2. Mes con más ventas
mes_max = df.loc[df["ventas"].idxmax(), "mes"]
print("\nMES CON MÁS VENTAS:", mes_max)

# 3. Gráfico de líneas
plt.plot(df["mes"], df["ventas"], marker="o")
plt.title("Ventas Mensuales")
plt.xlabel("Mes")
plt.ylabel("Ventas")
plt.xticks(rotation=45)
plt.grid()
plt.show()

# 4. Meses con ventas mayores a 1500
print("\nMESES CON VENTAS > 1500:")
print(df[df["ventas"] > 1500])