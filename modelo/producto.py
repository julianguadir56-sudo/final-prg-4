from abc import ABC


class Producto(ABC):
    """Clase base abstracta de todos los productos de la tienda."""

    def __init__(self, nombre: str, valor: float):
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre es obligatorio.")
        if valor is None or valor <= 0:
            raise ValueError("El valor debe ser mayor que cero.")
        self.nombre = nombre
        self.valor = valor
