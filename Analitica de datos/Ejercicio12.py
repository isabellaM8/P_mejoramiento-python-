import random

# Crear matriz 4x4 con números aleatorios
matriz = []

for i in range(4):
    fila = []
    for j in range(4):
        fila.append(random.randint(1, 100))
    matriz.append(fila)

# 1. Mostrar la matriz
print("Matriz:")

for fila in matriz:
    print(fila)

# 2. Calcular suma de cada fila
print("\nSuma de cada fila:")

for i in range(4):
    print(f"Fila {i + 1}: {sum(matriz[i])}")

# 3. Calcular suma de cada columna
print("\nSuma de cada columna:")

for columna in range(4):
    suma_columna = 0

    for fila in range(4):
        suma_columna += matriz[fila][columna]

    print(f"Columna {columna + 1}: {suma_columna}")

# 4. Encontrar el número mayor
mayor = matriz[0][0]

for fila in matriz:
    for numero in fila:
        if numero > mayor:
            mayor = numero

print("\nNúmero mayor de la matriz:", mayor)