"""Script para las capturas del debug (composición y herencia).

Pon un breakpoint en la línea marcada y ejecuta en modo Debug.
En Variables/Watch expande: cliente > pedidos > [0] > productos
y por ejemplo plagas > (herencia: ProductoControl > Producto).
"""
from datetime import date

from modelo import (Antibiotico, Cliente, ControlFertilizantes, ControlPlagas,
                    Pedido, TipoAnimal)

plagas = ControlPlagas("ICA-001", "Insecticida X", 15, 50000, 7)
fertilizante = ControlFertilizantes("ICA-002", "Urea", 30, 80000, date(2023, 4, 1))
antibiotico = Antibiotico("Oxitetraciclina", 500, TipoAnimal.BOVINOS, 30000)

pedido1 = Pedido(date(2023, 4, 10), [plagas, fertilizante])
pedido2 = Pedido(date(2023, 4, 20), [antibiotico, plagas, fertilizante])

cliente = Cliente("Juan Pérez", "123456")
cliente.agregar_pedido(pedido1)
cliente.agregar_pedido(pedido2)

print(f"{cliente.nombre} tiene {len(cliente.pedidos)} pedidos")  # <- BREAKPOINT AQUÍ
