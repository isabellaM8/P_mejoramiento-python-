class Vehiculo:

    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def mostrar_datos(self):
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")


class Carro(Vehiculo):

    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)
        self.puertas = puertas

    def mostrar_datos(self):
        print("Datos del carro:")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Puertas: {self.puertas}")


class Moto(Vehiculo):

    def __init__(self, marca, modelo, cilindraje):
        super().__init__(marca, modelo)
        self.cilindraje = cilindraje

    def mostrar_datos(self):
        print("Datos de la moto:")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Cilindraje: {self.cilindraje}")


if __name__ == "__main__":

    carro1 = Carro("Toyota", "Corolla", 4)
    moto1 = Moto("Yamaha", "FZ", 150)

    carro1.mostrar_datos()
    print("-" * 30)

    moto1.mostrar_datos()