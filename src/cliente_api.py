import asyncio
import logging
from pathlib import Path
import httpx
import aiofiles

logging.basicConfig(level=logging.INFO, format="%(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


async def descargar_archivo_seguro():
    url = "https://httpbin.org/bytes/102400"
    destino = Path("data/descarga_stream.bin")

    timeout = httpx.Timeout(5.0)

    transport = httpx.AsyncHTTPTransport(retries=3)

    logger.info("Iniciando cliente HTTP")

    try:
        async with httpx.AsyncClient(timeout=timeout, transport=transport) as client:
            logger.info(f"Conectando a {url}")

            async with client.stream("GET", url) as response:

                response.raise_for_status()

                logger.info("Descargando archivo por streaming y guardando en disco")

                async with aiofiles.open(destino, "wb") as f:

                    async for chunk in response.aiter_bytes(chunk_size=8192):
                        await f.write(chunk)

        logger.info(
            f"Laboratorio 7:HTTP y consumo de APIs concluyo exitosamente y el archivo guardado en: {destino}"
        )

    except httpx.HTTPStatusError as e:
        logger.error(f"Error de la API. Código de estado: {e.response.status_code}")
    except httpx.RequestError as e:
        logger.error(f"Error de conexión o Timeout superado: {e}")


if __name__ == "__main__":

    asyncio.run(descargar_archivo_seguro())
