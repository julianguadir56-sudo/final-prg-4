from typing import List

from modelo.pedido import Pedido


class Cliente:
    """Un cliente puede tener muchos pedidos en su historial."""

    def __init__(self, nombre: str, cedula: str):
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre es obligatorio.")
        if not isinstance(cedula, str) or not cedula.strip():
            raise ValueError("La cédula es obligatoria.")
        self.nombre = nombre
        self.cedula = cedula
        self.pedidos: List[Pedido] = []

    def agregar_pedido(self, pedido: Pedido) -> None:
        if not isinstance(pedido, Pedido):
            raise ValueError("Se requiere un Pedido válido.")
        self.pedidos.append(pedido)
