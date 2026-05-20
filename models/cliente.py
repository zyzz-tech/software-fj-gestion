import re
from models.exceptions import DatosInvalidosError
from utils.logger import Logger

class Cliente:
    def __init__(self, id_cliente: str, nombre: str, email: str, telefono: str):
        self._id_cliente = id_cliente
        self._nombre = self._validar_nombre(nombre)
        self._email = self._validar_email(email)
        self._telefono = self._validar_telefono(telefono)
        Logger.log(f"Cliente creado: {nombre} ({id_cliente})")

    def _validar_nombre(self, nombre):
        if not nombre or len(nombre.strip()) < 3:
            raise DatosInvalidosError("El nombre debe tener al menos 3 caracteres")
        return nombre.strip().title()

    def _validar_email(self, email):
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(patron, email):
            raise DatosInvalidosError("Email con formato inválido")
        return email.lower()

    def _validar_telefono(self, telefono):
        if not re.match(r'^\+?[\d\s-]{8,15}$', telefono):
            raise DatosInvalidosError("Número de teléfono inválido")
        return telefono

    def get_id(self): return self._id_cliente
    def get_nombre(self): return self._nombre
    def get_email(self): return self._email

    def __str__(self):
        return f"Cliente[{self._id_cliente}] {self._nombre} - {self._email}"