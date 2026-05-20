from datetime import datetime
from models.cliente import Cliente
from models.servicio import Servicio
from models.exceptions import ReservaError
from utils.logger import Logger

class Reserva:
    def __init__(self, cliente: Cliente, servicio: Servicio, duracion: float):
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = self._validar_duracion(duracion)
        self.fecha = datetime.now()
        self.estado = "Pendiente"
        Logger.log(f"Reserva creada para {cliente.get_nombre()} - {servicio.nombre}")

    def _validar_duracion(self, duracion):
        if duracion <= 0:
            raise ReservaError("La duración debe ser mayor a 0")
        return duracion

    def confirmar(self):
        self.estado = "Confirmada"
        Logger.log(f"Reserva CONFIRMADA - {self.cliente.get_nombre()}", "SUCCESS")

    def cancelar(self):
        self.estado = "Cancelada"
        Logger.log(f"Reserva CANCELADA - {self.cliente.get_nombre()}", "WARNING")

    def calcular_costo_total(self, **kwargs) -> float:
        return self.servicio.calcular_costo(self.duracion, **kwargs)

    def __str__(self):
        return f"Reserva - {self.cliente.get_nombre()} | {self.servicio.nombre} | {self.estado}"