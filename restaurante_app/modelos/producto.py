
class Producto:
    # Constructor de la clase Producto
    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    # Metodo para mostrar informacion
    def mostrar_informacion(self):
        return str(self)

    # Metodo especial para representar el producto
    def __str__(self):
        return f"Producto: {self.nombre} | Categoria: {self.categoria} | Precio: ${self.precio:.2f}"
