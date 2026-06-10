class Empleado:

    def __init__(self, nombre, salario):
        self.__nombre = nombre
        self.__salario = salario

    def obtener_nombre(self):
        return self.__nombre

    def obtener_salario(self):
        return self.__salario

    def aumentar_salario(self, porcentaje):
        aumento = self.__salario * (porcentaje / 100)
        self.__salario += aumento


if __name__ == "__main__":

    empleado1 = Empleado("Laura Muñoz", 2000000)

    print("Nombre:", empleado1.obtener_nombre())
    print("Salario inicial:", empleado1.obtener_salario())

    empleado1.aumentar_salario(10)

    print("Nuevo salario:", empleado1.obtener_salario())