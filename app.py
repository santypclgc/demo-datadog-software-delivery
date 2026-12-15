def calcular_total(cantidad, precio_unitario):
    if cantidad <= 0:
        raise ValueError("La cantidad solicitada debe ser mayor a cero")

    if precio_unitario < 0:
        raise ValueError("El precio unitario no puede ser negativo")

    return round(cantidad * precio_unitario, 2)


def aplicar_descuento(total, porcentaje):
    if porcentaje < 0 or porcentaje > 100:
        raise ValueError("Porcentaje de descuento invalido")

    return round(total * (1 - porcentaje / 100), 2)


def validar_inventario(cantidad, stock):
    return cantidad > 0 and cantidad <= stock


def procesar_pedido(cantidad, precio, descuento, stock):
    if not validar_inventario(cantidad, stock):
        raise ValueError("Inventario insuficiente")

    total = calcular_total(cantidad, precio)

    return aplicar_descuento(total, descuento)


if __name__ == "__main__":
    resultado = procesar_pedido(5, 20, 10, 100)
    print(f"Pedido procesado. Total: ${resultado}")
