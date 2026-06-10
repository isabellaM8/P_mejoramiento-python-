# Clase Estudiante
class Estudiante:

    # Constructor
    def __init__(self, nombre, codigo, nota1, nota2, nota3):
        self.nombre = nombre
        self.codigo = codigo
        self.nota1 = nota1
        self.nota2 = nota2
        self.nota3 = nota3

    # Método para calcular el promedio
    def calcular_promedio(self):
        promedio = (self.nota1 + self.nota2 + self.nota3) / 3
        return promedio

    # Método para determinar si aprobó o reprobó
    def determinar_estado(self):
        promedio = self.calcular_promedio()

        if promedio >= 3.0:
            return "Aprobado"
        else:
            return "Reprobado"

    # Método para mostrar toda la información
    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Código: {self.codigo}")
        print(f"Nota 1: {self.nota1}")
        print(f"Nota 2: {self.nota2}")
        print(f"Nota 3: {self.nota3}")
        print(f"Promedio: {self.calcular_promedio():.2f}")
        print(f"Estado: {self.determinar_estado()}")
        print("-" * 30)


# Programa principal
if __name__ == "__main__":

    est1 = Estudiante("Juan Perez", "12345", 4.0, 3.5, 2.0)
    est2 = Estudiante("Camila Lopez", "12346", 4.5, 3.5, 1.0)
    est3 = Estudiante("Pablo Bolaños", "12347", 5.0, 3.5, 2.5)

    est1.mostrar_informacion()
    est2.mostrar_informacion()
    est3.mostrar_informacion()