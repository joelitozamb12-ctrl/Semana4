
# Importar las clases del proyecto
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

# Crear el objeto restaurante
restaurante = Restaurante("Sabores del Ecuador")

# Crear productos
producto1 = Producto("Encebollado", "Comida", 3.50)
producto2 = Producto("Arroz con pollo", "Comida", 4.00)
producto3 = Producto("Jugo natural", "Bebida", 1.50)

# Crear clientes
cliente1 = Cliente("Carlos Mendoza", "0991234567")
cliente2 = Cliente("Maria Lopez", "0987654321")

# Agregar productos al restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)

# Agregar clientes al restaurante
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar la informacion del restaurante
print("====================================")
print(" SISTEMA DE GESTION DE RESTAURANTE")
print("====================================")

print(restaurante)

# Mostrar productos y clientes
restaurante.mostrar_productos()
restaurante.mostrar_clientes()

print("\n====================================")
print(" SISTEMA EJECUTADO CORRECTAMENTE")
print("====================================")
