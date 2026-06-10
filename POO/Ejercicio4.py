class Producto:

    def __init__(self, codigo, nombre, precio, cantidad):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def vender(self, cantidad):
        if cantidad <= self.cantidad:
            self.cantidad -= cantidad
            print(f"Venta realizada. Cantidad disponible: {self.cantidad}")
        else:
            print("No hay suficientes unidades disponibles.")

    def reabastecer(self, cantidad):
        self.cantidad += cantidad
        print(f"Inventario actualizado. Cantidad disponible: {self.cantidad}")

    def mostrar_producto(self):
        print(f"Código: {self.codigo}")
        print(f"Nombre: {self.nombre}")
        print(f"Precio: {self.precio}")
        print(f"Cantidad disponible: {self.cantidad}")


if __name__ == "__main__":

    producto1 = Producto("P001", "Mouse", 45000, 20)

    producto1.mostrar_producto()

    producto1.vender(5)

    producto1.reabastecer(10)

    producto1.mostrar_producto()