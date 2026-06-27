# Archivo principal del proyecto

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Crear el restaurante
mi_restaurante = Restaurante()


# Crear productos

producto1 = Producto(
    "Hamburguesa Clásica",
    5.99,
    "Comida",
    True
)

producto2 = Producto(
    "Jugo Natural",
    2.50,
    "Bebida",
    True
)


# Crear clientes

cliente1 = Cliente(
    "Juan Pérez",
    22,
    "0991111111",
    True
)

cliente2 = Cliente(
    "María López",
    28,
    "0982222222",
    False
)


# Agregar productos

mi_restaurante.agregar_producto(producto1)
mi_restaurante.agregar_producto(producto2)


# Agregar clientes

mi_restaurante.agregar_cliente(cliente1)
mi_restaurante.agregar_cliente(cliente2)


# Mostrar información

mi_restaurante.mostrar_productos()
mi_restaurante.mostrar_clientes()