from datetime import datetime
import os

class Logger:
    @staticmethod
    def log(mensaje: str, nivel: str = "INFO"):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        linea = f"[{timestamp}] [{nivel}] {mensaje}\n"

        os.makedirs("data", exist_ok=True)
        with open("data/logs.txt", "a", encoding="utf-8") as f:
            f.write(linea)

        print(f"[{nivel}] {mensaje}")