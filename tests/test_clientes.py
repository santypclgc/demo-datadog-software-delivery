import time
import pytest
from clientes import validar_cliente


@pytest.mark.parametrize(
    "nombre, esperado",
    [
        ("Carlos", True),
        ("Maria", True),
        ("ABC", True),
        ("AB", False),
        ("", False),
        (None, False),
    ],
    ids=[
        "cliente_valido",
        "cliente_valido_alternativo",
        "longitud_minima",
        "nombre_corto",
        "nombre_vacio",
        "nombre_nulo",
    ]
)
def test_validar_cliente(nombre, esperado):
    time.sleep(1)

    assert validar_cliente(nombre) == esperado
