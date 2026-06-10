import pandas as pd

# Crear DataFrame
datos = {
    "Nombre": ["Ana", "Luis", "Carlos", "María"],
    "Nota": [4.5, 3.2, 2.8, 4.0]
}

df = pd.DataFrame(datos)

# 1. Mostrar estudiantes aprobados
aprobados = df[df["Nota"] >= 3.0]

print("Estudiantes aprobados:")
print(aprobados)

# 2. Calcular promedio general
promedio = df["Nota"].mean()

print("\nPromedio general:")
print(promedio)

# 3. Mostrar nota más alta
nota_maxima = df["Nota"].max()

print("\nNota más alta:")
print(nota_maxima)

# 4. Agregar columna Estado
df["Estado"] = df["Nota"].apply(
    lambda nota: "Aprobado" if nota >= 3.0 else "Reprobado"
)

print("\nDataFrame con Estado:")
print(df)