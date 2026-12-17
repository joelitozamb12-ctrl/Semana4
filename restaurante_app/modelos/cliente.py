
class Cliente:
    # Constructor de la clase Cliente
    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono

    # Metodo para mostrar informacion del cliente
    def mostrar_informacion(self):
        return str(self)

    # Metodo especial para representar al cliente
    def __str__(self):
        return f"Cliente: {self.nombre} | Telefono: {self.telefono}"
