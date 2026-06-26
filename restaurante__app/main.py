# Archivo principal del programa

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Crear el restaurante
restaurante = Restaurante()

# Crear productos
producto1 = Producto("Hamburguesa", 5.50, 20, True)
producto2 = Producto("Pizza Familiar", 12.99, 10, True)

# Crear clientes
cliente1 = Cliente("María López", 22, "0987654321", True)
cliente2 = Cliente("Carlos Pérez", 30, "0991234567", True)

# Agregar productos
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)

# Agregar clientes
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar información
restaurante.mostrar_productos()
restaurante.mostrar_clientes()