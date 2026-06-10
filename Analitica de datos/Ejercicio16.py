import os
import pandas as pd

# 1. Cargar el archivo CSV desde la misma carpeta del script
csv_path = os.path.join(os.path.dirname(__file__), "clientes.csv")
if not os.path.exists(csv_path):
    raise FileNotFoundError(f"No se encontró el archivo: {csv_path}")

clientes = pd.read_csv(csv_path)

# 2. Mostrar los primeros 10 registros
print("PRIMEROS 10 REGISTROS")
print(clientes.head(10))

# 3. Calcular la edad promedio
edad_promedio = clientes["edad"].mean()
print("\nEDAD PROMEDIO:")
print(edad_promedio)

# 4. Mostrar cuántos clientes pertenecen a cada ciudad
print("\nCLIENTES POR CIUDAD:")
print(clientes["ciudad"].value_counts())

# 5. Identificar el cliente con mayor edad
cliente_mayor = clientes.loc[clientes["edad"].idxmax()]

print("\nCLIENTE CON MAYOR EDAD:")
print(cliente_mayor)