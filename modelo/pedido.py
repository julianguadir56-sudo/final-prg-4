from datetime import date, datetime
from typing import List

from modelo.producto import Producto


class Pedido:
    """Factura compuesta por uno o más productos."""

    def __init__(self, fecha: date, productos: List[Producto]):
        if not isinstance(fecha, (date, datetime)):
            raise ValueError("La fecha es obligatoria.")
        if not productos:
            raise ValueError("El pedido debe tener al menos un producto.")
        self.fecha = fecha
        self.productos = list(productos)

    @property
    def valor_total(self) -> float:
        return sum(p.valor for p in self.productos)
