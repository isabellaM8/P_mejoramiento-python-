class Persona:

    def __init__(self, nombre, identificacion):
        self.nombre = nombre
        self.identificacion = identificacion

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Identificación: {self.identificacion}")


class Estudiante(Persona):

    def __init__(self, nombre, identificacion, carrera, semestre):
        super().__init__(nombre, identificacion)
        self.carrera = carrera
        self.semestre = semestre

    def mostrar_informacion(self):
        print("Información del Estudiante")
        print(f"Nombre: {self.nombre}")
        print(f"Identificación: {self.identificacion}")
        print(f"Carrera: {self.carrera}")
        print(f"Semestre: {self.semestre}")


class Profesor(Persona):

    def __init__(self, nombre, identificacion, profesion, salario):
        super().__init__(nombre, identificacion)
        self.profesion = profesion
        self.salario = salario

    def mostrar_informacion(self):
        print("Información del Profesor")
        print(f"Nombre: {self.nombre}")
        print(f"Identificación: {self.identificacion}")
        print(f"Profesión: {self.profesion}")
        print(f"Salario: {self.salario}")


if __name__ == "__main__":

    estudiante1 = Estudiante(
        "Laura Muñoz",
        "100123456",
        "Análisis y Desarrollo de Software",
        4
    )

    profesor1 = Profesor(
        "Carlos Gómez",
        "80123456",
        "Ingeniero de Sistemas",
        3500000
    )

    estudiante1.mostrar_informacion()
    print("-" * 30)

    profesor1.mostrar_informacion()