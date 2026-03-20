from modelos import Producto, Servicio

class Inventario:
    def __init__(self):
        self.items = []

    def agregar_item(self, item):
        self.items.append(item)

    def buscar_por_id(self, id):
        for item in self.items:
            if item.id == id:
                return item
        return None

    def mostrar_todo(self):
        print("\n" + "--- CATÁLOGO DISPONIBLE ---".center(40))
        for item in self.items:
            tipo = "PROD" if isinstance(item, Producto) else "SERV"
            print(f"[{tipo}] ID: {item.id} | {item.nombre.ljust(20)} | ${item.precio}")