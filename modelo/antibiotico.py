from modelo.producto import Producto
from modelo.tipo_animal import TipoAnimal


class Antibiotico(Producto):
    DOSIS_MIN = 400
    DOSIS_MAX = 600

    def __init__(self, nombre: str, dosis: float, tipo_animal: TipoAnimal, precio: float):
        super().__init__(nombre, precio)
        if dosis is None or not (self.DOSIS_MIN <= dosis <= self.DOSIS_MAX):
            raise ValueError("La dosis debe estar entre 400 y 600 Kg.")
        if not isinstance(tipo_animal, TipoAnimal):
            raise ValueError("El tipo de animal es obligatorio.")
        self.dosis = dosis
        self.tipo_animal = tipo_animal
