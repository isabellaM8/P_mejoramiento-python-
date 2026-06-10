# Lista de ventas diarias
ventas = [120000, 150000, 98000, 175000, 110000, 130000, 160000]

# 1. Calcular el total de ventas
total_ventas = sum(ventas)

# 2. Calcular el promedio de ventas
promedio_ventas = total_ventas / len(ventas)

# 3. Encontrar la venta más alta y la más baja
venta_maxima = max(ventas)
venta_minima = min(ventas)

# 4. Mostrar cuántos días superaron los $130000
dias_superiores = 0

for venta in ventas:
    if venta > 130000:
        dias_superiores += 1

# Mostrar resultados
print("Total de ventas:", total_ventas)
print("Promedio de ventas:", promedio_ventas)
print("Venta más alta:", venta_maxima)
print("Venta más baja:", venta_minima)
print("Días con ventas superiores a $130000:", dias_superiores)