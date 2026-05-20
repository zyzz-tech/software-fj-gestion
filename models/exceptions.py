class GestionException(Exception):
    pass

class DatosInvalidosError(GestionException):
    def __init__(self, mensaje):
        super().__init__(f"❌ Datos inválidos: {mensaje}")

class ReservaError(GestionException):
    def __init__(self, mensaje):
        super().__init__(f"❌ Error en reserva: {mensaje}")