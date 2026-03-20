class Item:
    def __init__(self, id, nombre, precio):
        self.id = id
        self.nombre = nombre
        self.precio = precio

class Producto(Item):
    def __init__(self, id, nombre, precio, stock, categoria):
        super().__init__(id, nombre, precio)
        self.stock = stock
        self.categoria = categoria

    def reducir_stock(self, cantidad):
        if self.stock >= cantidad:
            self.stock -= cantidad
            return True
        return False

class Servicio(Item):
    def __init__(self, id, nombre, precio, duracion_estimada):
        super().__init__(id, nombre, precio)
        self.duracion_estimada = duracion_estimada
        self.estado = "Pendiente"