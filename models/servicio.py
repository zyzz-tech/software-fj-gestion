from abc import ABC, abstractmethod
from models.exceptions import DatosInvalidosError

class Servicio(ABC):
    def __init__(self, codigo: str, nombre: str, precio_base: float):
        self.codigo = codigo
        self.nombre = nombre
        self.precio_base = self._validar_precio(precio_base)

    def _validar_precio(self, precio):
        if precio <= 0:
            raise DatosInvalidosError("El precio base debe ser mayor a 0")
        return precio

    @abstractmethod
    def calcular_costo(self, duracion: float, **kwargs) -> float:
        pass

    @abstractmethod
    def describir(self) -> str:
        pass

    def __str__(self):
        return f"{self.nombre} ({self.codigo}) - ${self.precio_base:.2f}"


class ReservaSala(Servicio):
    def __init__(self, codigo, nombre, precio_base, capacidad: int):
        super().__init__(codigo, nombre, precio_base)
        self.capacidad = capacidad

    def calcular_costo(self, duracion: float, con_equipos: bool = False) -> float:
        costo = self.precio_base * duracion
        if con_equipos:
            costo *= 1.3
        return round(costo, 2)

    def describir(self):
        return f"Sala para {self.capacidad} personas. Precio por hora: ${self.precio_base}"


class AlquilerEquipo(Servicio):
    def __init__(self, codigo, nombre, precio_base, tipo_equipo: str):
        super().__init__(codigo, nombre, precio_base)
        self.tipo_equipo = tipo_equipo

    def calcular_costo(self, duracion: float, seguro: bool = False) -> float:
        costo = self.precio_base * duracion
        if seguro:
            costo *= 1.15
        return round(costo, 2)

    def describir(self):
        return f"Alquiler de {self.tipo_equipo}. Precio por hora: ${self.precio_base}"


class AsesoriaEspecializada(Servicio):
    def __init__(self, codigo, nombre, precio_base, especialidad: str):
        super().__init__(codigo, nombre, precio_base)
        self.especialidad = especialidad

    def calcular_costo(self, duracion: float, nivel: str = "estandar") -> float:
        costo = self.precio_base * duracion
        if nivel == "premium":
            costo *= 1.5
        return round(costo, 2)

    def describir(self):
        return f"Asesoría en {self.especialidad}. Precio por hora: ${self.precio_base}"