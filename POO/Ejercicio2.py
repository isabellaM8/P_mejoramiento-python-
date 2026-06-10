class CuentaBancaria:

    def __init__(self, titular, numeroDeCuenta, saldo):
        self.titular = titular
        self.numeroDeCuenta = numeroDeCuenta
        self.saldo = saldo

    def depositar(self, cantidad):
        self.saldo += cantidad
        print(f"Depósito realizado. Saldo actual: {self.saldo}")

    def retirar(self, cantidad):
        if cantidad <= self.saldo:
            self.saldo -= cantidad
            print(f"Retiro realizado. Saldo actual: {self.saldo}")
        else:
            print(f"No es posible retirar esa cantidad. {self.titular}, Saldo insuficiente.")

    def consultar_saldo(self):
        print(f"Saldo actual: {self.saldo}")


if __name__ == "__main__":

    cuenta1 = CuentaBancaria("Laura Muñoz", "1001", 500000)

    cuenta1.consultar_saldo()

    cuenta1.depositar(200000)

    cuenta1.retirar(100000)

    cuenta1.retirar(1000000)

    cuenta1.consultar_saldo()