class Pago:

    def procesar_pago(self):
        pass


class PagoTarjeta(Pago):

    def procesar_pago(self):
        print("Pago procesado con tarjeta.")


class PagoEfectivo(Pago):

    def procesar_pago(self):
        print("Pago realizado en efectivo.")


class PagoTransferencia(Pago):

    def procesar_pago(self):
        print("Pago realizado por transferencia bancaria.")


if __name__ == "__main__":

    pago1 = PagoTarjeta()
    pago2 = PagoEfectivo()
    pago3 = PagoTransferencia()

    pago1.procesar_pago()
    pago2.procesar_pago()
    pago3.procesar_pago()