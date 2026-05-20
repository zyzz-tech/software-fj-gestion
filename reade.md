# Software FJ Gestión

Sistema integral de gestión para Software FJ, desarrollado en Python con Programación Orientada a Objetos (POO) y manejo de excepciones personalizadas.

## Estructura del Proyecto

```
software_fj_gestion/
├── main.py                  # Punto de entrada y demostración del sistema
├── models/
│   ├── __init__.py
│   ├── cliente.py           # Clase Cliente con validaciones
│   ├── exceptions.py        # Excepciones personalizadas
│   ├── reserva.py           # Clase Reserva
│   └── servicio.py          # Clase abstracta Servicio y sus implementaciones
├── utils/
│   ├── __init__.py
│   └── logger.py            # Logger para registro de eventos
└── reade.md                 # Documentación del proyecto
```

## Clases Principales

- **`Cliente`** — Representa un cliente del sistema. Valida nombre, email y teléfono.
- **`Servicio`** (ABC) — Clase abstracta base para servicios. Implementada por:
  - **`ReservaSala`** — Reserva de salas con costo por hora y opción de equipos.
  - **`AlquilerEquipo`** — Alquiler de equipos con opción de seguro.
  - **`AsesoriaEspecializada`** — Asesoría con nivel estándar o premium.
- **`Reserva`** — Gestiona la reserva de un servicio por parte de un cliente.
- **`Logger`** — Registra eventos en consola y archivo (`data/logs.txt`).

## Excepciones Personalizadas

- `GestionException` — Excepción base del sistema.
- `DatosInvalidosError` — Datos de entrada inválidos.
- `ReservaError` — Errores relacionados con reservas.

## Ejecución

```bash
python main.py
```

## Requisitos

- Python 3.8+
- No requiere dependencias externas
