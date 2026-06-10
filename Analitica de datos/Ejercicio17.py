import os
import pandas as pd
import matplotlib.pyplot as plt

# 1. Asegurar que el directorio actual es el del script
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

notas = pd.read_csv("notas_estudiantes.csv")

# Calcular promedio por estudiante
notas["promedio"] = notas[["nota1", "nota2", "nota3"]].mean(axis=1)

print("PROMEDIO POR ESTUDIANTE:")
print(notas[["nombre", "promedio"]])

# 2. Determinar cuántos estudiantes aprobaron
# Se considera aprobado con promedio >= 3.0
aprobados = (notas["promedio"] >= 3.0).sum()

print("\nESTUDIANTES APROBADOS:")
print(aprobados)

# 3. Mostrar la nota más alta del curso
nota_mas_alta = notas[["nota1", "nota2", "nota3"]].max().max()

print("\nNOTA MÁS ALTA DEL CURSO:")
print(nota_mas_alta)

# 4. Generar gráfico de barras con los promedios
plt.bar(notas["nombre"], notas["promedio"])
plt.title("Promedio por Estudiante")
plt.xlabel("Estudiantes")
plt.ylabel("Promedio")
plt.show()