def validar_cliente(nombre):
    return isinstance(nombre, str) and len(nombre.strip()) >= 3
