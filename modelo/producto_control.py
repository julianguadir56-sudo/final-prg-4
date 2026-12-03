from modelo.producto import Producto


class ProductoControl(Producto):
    """Producto de control (fertilizantes y control de plagas)."""

    def __init__(self, registro_ica: str, nombre: str,
                 frecuencia_aplicacion_dias: int, valor: float):
        super().__init__(nombre, valor)
        if not isinstance(registro_ica, str) or not registro_ica.strip():
            raise ValueError("El registro ICA es obligatorio.")
        if frecuencia_aplicacion_dias is None or frecuencia_aplicacion_dias <= 0:
            raise ValueError("La frecuencia debe ser mayor que cero.")
        self.registro_ica = registro_ica
        self.frecuencia_aplicacion_dias = frecuencia_aplicacion_dias
