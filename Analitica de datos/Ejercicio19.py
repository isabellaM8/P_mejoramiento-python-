import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Cargar archivo desde la misma carpeta del script
data_path = Path(__file__).resolve().parent / "temperaturas.csv"
if not data_path.exists():
    raise FileNotFoundError(f"No se encontró el archivo: {data_path}")

df = pd.read_csv(data_path)

# 1. Máxima, mínima y promedio
print("TEMPERATURA MÁXIMA:", df["temperatura"].max())
print("TEMPERATURA MÍNIMA:", df["temperatura"].min())
print("TEMPERATURA PROMEDIO:", df["temperatura"].mean())

# 2. Día más caluroso
dia_max = df.loc[df["temperatura"].idxmax(), "dia"]
print("\nDÍA MÁS CALUROSO:", dia_max)

# 3. Gráfico de líneas
plt.plot(df["dia"], df["temperatura"], marker="o")
plt.title("Temperaturas de la semana")
plt.xlabel("Día")
plt.ylabel("Temperatura (°C)")
plt.xticks(rotation=45)
plt.grid()
plt.show()

# 4. Temperaturas mayores a 30°C
print("\nTEMPERATURAS MAYORES A 30°C:")
print(df[df["temperatura"] > 30])