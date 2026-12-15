import unittest
from app import (
    calcular_total,
    aplicar_descuento,
    validar_inventario,
    procesar_pedido
)


class TestPedidos(unittest.TestCase):

    def test_calcular_total(self):
        self.assertEqual(calcular_total(5, 20), 100)

    def test_cantidad_invalida(self):
        with self.assertRaises(ValueError):
            calcular_total(0, 20)

    def test_precio_negativo(self):
        with self.assertRaises(ValueError):
            calcular_total(5, -20)

    def test_aplicar_descuento(self):
        self.assertEqual(aplicar_descuento(100, 10), 90)

    def test_descuento_invalido(self):
        with self.assertRaises(ValueError):
            aplicar_descuento(100, 150)

    def test_inventario_disponible(self):
        self.assertTrue(validar_inventario(5, 100))

    def test_inventario_insuficiente(self):
        self.assertFalse(validar_inventario(150, 100))

    def test_procesar_pedido(self):
        self.assertEqual(
            procesar_pedido(5, 20, 10, 100), 90
        )

    def test_pedido_sin_inventario(self):
        with self.assertRaises(ValueError):
            procesar_pedido(150, 20, 10, 100)


if __name__ == "__main__":
    unittest.main()
