from models.cliente import Cliente
from models.servicio import ReservaSala, AlquilerEquipo, AsesoriaEspecializada
from models.reserva import Reserva
from models.exceptions import DatosInvalidosError, ReservaError
from utils.logger import Logger

def demostrar_sistema():
    Logger.log("=== INICIO DEL SISTEMA SOFTWARE FJ ===", "SUCCESS")
    print("\n>>> SISTEMA INTEGRAL DE GESTION SOFTWARE FJ <<<\n")

    try:
        c1 = Cliente("C001", "Juan Pérez", "juan@email.com", "3001234567")
        
        s1 = ReservaSala("S001", "Sala Ejecutiva", 45000, 10)
        s2 = AlquilerEquipo("E001", "Laptop Dell", 35000, "Portátil")
        s3 = AsesoriaEspecializada("A001", "Asesoría Python", 80000, "Backend")

        r1 = Reserva(c1, s1, 4)
        r1.confirmar()

        print(f"Reserva exitosa - Costo: ${r1.calcular_costo_total():,}")

        Logger.log("Demostración completada con éxito", "SUCCESS")

    except Exception as e:
        Logger.log(f"Error: {e}", "ERROR")

if __name__ == "__main__":
    demostrar_sistema()