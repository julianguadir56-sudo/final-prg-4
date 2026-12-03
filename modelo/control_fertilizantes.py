from datetime import date, datetime

from modelo.producto_control import ProductoControl


class ControlFertilizantes(ProductoControl):
    def __init__(self, registro_ica: str, nombre: str,
                 frecuencia_aplicacion_dias: int, valor: float,
                 fecha_ultima_aplicacion: date):
        super().__init__(registro_ica, nombre, frecuencia_aplicacion_dias, valor)
        if not isinstance(fecha_ultima_aplicacion, (date, datetime)):
            raise ValueError("La fecha de última aplicación es obligatoria.")
        self.fecha_ultima_aplicacion = fecha_ultima_aplicacion
