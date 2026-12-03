import unittest
from datetime import date

from modelo import (Antibiotico, Cliente, ControlFertilizantes, ControlPlagas,
                    Pedido, Producto, ProductoControl, TipoAnimal)


class TestProductos(unittest.TestCase):
    def test_control_plagas_valido(self):
        p = ControlPlagas("ICA-001", "Insecticida X", 15, 50000, 7)
        self.assertEqual(7, p.periodo_carencia_dias)
        self.assertIsInstance(p, ProductoControl)
        self.assertIsInstance(p, Producto)

    def test_control_fertilizantes_valido(self):
        f = ControlFertilizantes("ICA-002", "Urea", 30, 80000, date(2023, 4, 1))
        self.assertEqual(date(2023, 4, 1), f.fecha_ultima_aplicacion)
        self.assertIsInstance(f, ProductoControl)

    def test_producto_control_sin_registro_ica(self):
        with self.assertRaises(ValueError):
            ControlPlagas("", "Insecticida", 15, 50000, 7)

    def test_producto_control_frecuencia_invalida(self):
        with self.assertRaises(ValueError):
            ControlPlagas("ICA-001", "Insecticida", 0, 50000, 7)

    def test_fertilizante_sin_fecha(self):
        with self.assertRaises(ValueError):
            ControlFertilizantes("ICA-002", "Urea", 30, 80000, None)

    def test_antibiotico_valido(self):
        a = Antibiotico("Oxitetraciclina", 500, TipoAnimal.PORCINOS, 30000)
        self.assertEqual(TipoAnimal.PORCINOS, a.tipo_animal)
        self.assertIsInstance(a, Producto)

    def test_antibiotico_dosis_fuera_de_rango(self):
        for dosis in (399, 601):
            with self.subTest(dosis=dosis):
                with self.assertRaises(ValueError):
                    Antibiotico("Oxitetraciclina", dosis, TipoAnimal.BOVINOS, 30000)

    def test_producto_es_abstracto_en_jerarquia(self):
        with self.assertRaises(ValueError):
            Antibiotico("", 500, TipoAnimal.BOVINOS, 30000)


class TestPedidoCliente(unittest.TestCase):
    def test_pedido_sin_productos(self):
        with self.assertRaises(ValueError):
            Pedido(date.today(), [])

    def test_pedido_calcula_valor_total(self):
        productos = [
            ControlPlagas("ICA-001", "Insecticida", 15, 50000, 7),
            Antibiotico("Oxitetraciclina", 500, TipoAnimal.BOVINOS, 30000),
        ]
        pedido = Pedido(date.today(), productos)
        self.assertEqual(80000, pedido.valor_total)

    def test_pedido_sin_fecha(self):
        prod = [Antibiotico("Amoxicilina", 450, TipoAnimal.CAPRINOS, 20000)]
        with self.assertRaises(ValueError):
            Pedido(None, prod)

    def test_cliente_con_muchos_pedidos(self):
        cliente = Cliente("Juan Pérez", "123456")
        prod = [Antibiotico("Amoxicilina", 450, TipoAnimal.CAPRINOS, 20000)]
        cliente.agregar_pedido(Pedido(date(2023, 4, 1), prod))
        cliente.agregar_pedido(Pedido(date(2023, 4, 2), prod))
        self.assertEqual(2, len(cliente.pedidos))

    def test_cliente_sin_cedula(self):
        with self.assertRaises(ValueError):
            Cliente("Juan", "")

    def test_cliente_sin_nombre(self):
        with self.assertRaises(ValueError):
            Cliente("", "123")


if __name__ == "__main__":
    unittest.main()
