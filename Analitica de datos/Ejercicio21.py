import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt

engine = create_engine("postgresql+psycopg2://postgres:1234@localhost:5432/biblioteca_db")

# Cargar tablas
usuarios = pd.read_sql("SELECT * FROM usuarios", engine)
libros = pd.read_sql("SELECT * FROM libros", engine)
prestamos = pd.read_sql("SELECT * FROM prestamos", engine)

# 🔥 UNIR TABLAS (MEJORA IMPORTANTE)
prestamos_detalle = prestamos.merge(usuarios, on="id_usuario", how="left")
prestamos_detalle = prestamos_detalle.merge(libros, on="id_libro", how="left")

# 1. Libros disponibles
print("LIBROS DISPONIBLES:")
print(libros[libros["disponible"] == True][["titulo", "autor", "categoria"]])

# 2. Préstamos realizados (con nombres)
print("\nPRÉSTAMOS REALIZADOS:")
print(prestamos_detalle[["nombre", "titulo", "fecha_prestamo", "fecha_devolucion"]])

# 3. Usuarios con más préstamos (con nombres)
print("\nUSUARIOS CON MÁS PRÉSTAMOS:")
print(prestamos_detalle["nombre"].value_counts())

# 4. Libros por categoría
print("\nLIBROS POR CATEGORÍA:")
print(libros["categoria"].value_counts())

# 5. Préstamos por mes
prestamos_detalle["fecha_prestamo"] = pd.to_datetime(prestamos_detalle["fecha_prestamo"])
prestamos_detalle["mes"] = prestamos_detalle["fecha_prestamo"].dt.month_name()

prestamos_mes = prestamos_detalle["mes"].value_counts()

print("\nPRÉSTAMOS POR MES:")
print(prestamos_mes)

# 6. Gráfico
prestamos_mes = prestamos_mes.sort_index()

plt.plot(prestamos_mes.index, prestamos_mes.values, marker="o")
plt.title("Préstamos Mensuales")
plt.xlabel("Mes")
plt.ylabel("Cantidad de Préstamos")
plt.grid()
plt.xticks(rotation=45)
plt.show()