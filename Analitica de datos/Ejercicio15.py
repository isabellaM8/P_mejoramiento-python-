import matplotlib.pyplot as plt

# Datos de ventas mensuales
meses = ["Enero", "Febrero", "Marzo", "Abril"]
ventas = [120, 150, 100, 180]

# Crear gráfico de barras
plt.bar(meses, ventas)

# Título del gráfico
plt.title("Ventas Mensuales")

# Etiquetas de los ejes
plt.xlabel("Mes")
plt.ylabel("Ventas")

# Mostrar los valores sobre cada barra
for i in range(len(meses)):
    plt.text(i, ventas[i], str(ventas[i]))

# Mostrar el gráfico
plt.show()