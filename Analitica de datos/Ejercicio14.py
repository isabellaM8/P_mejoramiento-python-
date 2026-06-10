import pandas as pd

# Crear DataFrame
datos = {
    "Producto": ["Mouse", "Teclado", "Monitor"],
    "Precio": [45000, 80000, 650000]
}

df = pd.DataFrame(datos)

# 1. Crear columna IVA (19%)
df["IVA"] = df["Precio"] * 0.19

# 2. Crear columna Precio_Final
df["Precio_Final"] = df["Precio"] + df["IVA"]

# 3. Ordenar productos por precio
productos_ordenados = df.sort_values(by="Precio")

# 4. Mostrar productos con precio mayor a $50000
productos_mayores = df[df["Precio"] > 50000]

# Mostrar resultados
print("DataFrame completo:")
print(df)

print("\nProductos ordenados por precio:")
print(productos_ordenados)

print("\nProductos con precio mayor a $50000:")
print(productos_mayores)