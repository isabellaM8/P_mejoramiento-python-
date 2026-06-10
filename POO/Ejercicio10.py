class Habitacion:

    def __init__(self, numero, tipo, precio):
        self.numero = numero
        self.tipo = tipo
        self.precio = precio
        self.disponible = True


class Cliente:

    def __init__(self, nombre, documento):
        self.nombre = nombre
        self.documento = documento


class Reserva:

    def __init__(self, cliente, habitacion, dias):
        self.cliente = cliente
        self.habitacion = habitacion
        self.dias = dias

    def calcular_costo_total(self):
        return self.habitacion.precio * self.dias

    def mostrar_reserva(self):
        print(f"Cliente: {self.cliente.nombre}")
        print(f"Documento: {self.cliente.documento}")
        print(f"Habitación: {self.habitacion.numero}")
        print(f"Tipo: {self.habitacion.tipo}")
        print(f"Días: {self.dias}")
        print(f"Costo total: {self.calcular_costo_total()}")


if __name__ == "__main__":

    habitacion1 = Habitacion(101, "Sencilla", 120000)
    habitacion2 = Habitacion(102, "Doble", 180000)

    cliente1 = Cliente("Laura Muñoz", "100123456")

    reserva1 = Reserva(cliente1, habitacion1, 3)

    habitacion1.disponible = False

    reserva1.mostrar_reserva()