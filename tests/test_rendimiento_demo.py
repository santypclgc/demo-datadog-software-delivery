import os
import time
import pytest


def procesar_factura():

    escenario = os.getenv("ESCENARIO", "normal")

    if escenario == "lento":
        time.sleep(20)
    else:
        time.sleep(0.2)

    cantidad = 10
    precio_unitario = 25

    subtotal = cantidad * precio_unitario

    return subtotal


@pytest.mark.skipif(
    False,
    reason="datadog_itr_unskippable"
)
def test_rendimiento_procesar_factura():

    resultado = procesar_factura()

    assert resultado == 250
