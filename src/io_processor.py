import csv
import json
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


def procesar_datos():
    input_path = Path("data/ventas.csv")
    output_path = Path("data/resultado.json")

    logger.info("Leyendo archivo CSV...")
    with input_path.open(mode="r", encoding="utf-8") as f:
        datos = list(csv.DictReader(f))

    logger.info("Guardando archivo JSON...")
    with output_path.open(mode="w", encoding="utf-8") as f:
        json.dump(datos, f, indent=4)

    logger.info("¡Laboratorio 6: Librería estandar y E/S completado")


if __name__ == "__main__":
    procesar_datos()
