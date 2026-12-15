import os
import time
import pytest

intentos = 0


@pytest.mark.skipif(
    os.getenv("ESCENARIO") != "intermitente",
    reason="Prueba exclusiva de demostracion"
)
def test_conexion_intermitente():
    global intentos

    intentos += 1
    time.sleep(1)

    print(f"Intento de conexion: {intentos}")

    assert intentos > 1, (
        "Error temporal de conexion con el servicio externo"
    )
