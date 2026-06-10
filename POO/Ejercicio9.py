class Libro:

    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponible = True

    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"El libro '{self.titulo}' ha sido prestado.")
        else:
            print(f"El libro '{self.titulo}' no está disponible.")

    def devolver(self):
        self.disponible = True
        print(f"El libro '{self.titulo}' ha sido devuelto.")


class Usuario:

    def __init__(self, nombre, identificacion):
        self.nombre = nombre
        self.identificacion = identificacion


if __name__ == "__main__":

    libro1 = Libro("Python Básico", "Juan Pérez")
    libro2 = Libro("Programación Orientada a Objetos", "Ana Gómez")

    usuario1 = Usuario("Laura Muñoz", "100123456")

    libro1.prestar()

    libro1.prestar()

    libro1.devolver()

    print("\nLibros disponibles:")

    if libro1.disponible:
        print(libro1.titulo)

    if libro2.disponible:
        print(libro2.titulo)