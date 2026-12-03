from modelo.producto_control import ProductoControl


class ControlPlagas(ProductoControl):
    def __init__(self, registro_ica: str, nombre: str,
                 frecuencia_aplicacion_dias: int, valor: float,
                 periodo_carencia_dias: int):
        super().__init__(registro_ica, nombre, frecuencia_aplicacion_dias, valor)
        if periodo_carencia_dias is None or periodo_carencia_dias < 0:
            raise ValueError("El periodo de carencia es obligatorio y no puede ser negativo.")
        self.periodo_carencia_dias = periodo_carencia_dias
