from pymongo import MongoClient
from datetime import datetime
from modelos import Producto, Servicio

class Inventario:
    def __init__(self):
        # 1. Conexión a tu Cluster en la nube
        self.cliente = MongoClient('mongodb+srv://bikePos:bikegonzlautaro@cluster0.liraboj.mongodb.net/?appName=Cluster0')
        
        # 2. Creación/Selección de Base de Datos y Colecciones
        self.db = self.cliente['BikePOS_DB']
        self.coleccion = self.db['catalogo']
        self.coleccion_ventas = self.db['ventas']

    def agregar_item(self, item):
        # Convertimos el objeto a un diccionario compatible con MongoDB
        documento = vars(item).copy()
        documento["tipo"] = "Producto" if isinstance(item, Producto) else "Servicio"
        
        # Guardamos solo si el ID no existe ya en la nube
        if not self.coleccion.find_one({"id": item.id}):
            self.coleccion.insert_one(documento)

    def buscar_por_id(self, id_buscado):
        # Buscamos en MongoDB
        datos = self.coleccion.find_one({"id": id_buscado})
        
        if datos:
            datos.pop('_id', None) # Quitamos el ID interno de Mongo
            tipo = datos.pop('tipo', None)
            
            # Reconstruimos el objeto para main.py
            if tipo == "Producto":
                return Producto(**datos)
            elif tipo == "Servicio":
                # Sacamos el estado para que el __init__ no dé error
                estado_guardado = datos.pop('estado', 'Pendiente')
                
                # Reconstruimos el objeto con los datos limpios
                servicio_recuperado = Servicio(**datos)
                
                # Le devolvemos el estado que tenía en la base de datos
                servicio_recuperado.estado = estado_guardado
                
                return servicio_recuperado
        return None

    def mostrar_todo(self):
        print("\n" + "--- CATÁLOGO DE LA TIENDA ---".center(45))
        documentos = self.coleccion.find()
        
        for doc in documentos:
            tipo = "PROD" if doc.get("tipo") == "Producto" else "SERV"
            nombre = doc.get("nombre", "Sin nombre")
            precio = doc.get("precio", 0)
            id_item = doc.get("id", "N/A")
            print(f"[{tipo}] ID: {id_item} | {nombre.ljust(20)} | ${precio}")

    def actualizar_stock_db(self, id_item, nuevo_stock):
        # Actualiza el stock directamente en MongoDB
        self.coleccion.update_one(
            {"id": id_item},
            {"$set": {"stock": nuevo_stock}}
        )

    def registrar_venta(self, descripcion, total):
        # Crea el ticket (boleta)
        nueva_venta = {
            "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "descripcion": descripcion,
            "total": total
        }
        self.coleccion_ventas.insert_one(nueva_venta)

    def mostrar_cierre_caja(self):
        print("\n" + "--- RESUMEN DE CAJA ---".center(45))
        ventas = self.coleccion_ventas.find()
        total_dia = 0
        
        for v in ventas:
            print(f"[{v['fecha']}] {v['descripcion']} | ${v['total']}")
            total_dia += v['total']
            
        print("-" * 45)
        print(f"TOTAL RECAUDADO: ${total_dia}")
        print("-" * 45)

    def modificar_precio_stock(self, id_item, nuevo_precio, nuevo_stock):
        # Actualiza el precio y el stock en MongoDB
        resultado = self.coleccion.update_one(
            {"id": id_item},
            {"$set": {"precio": nuevo_precio, "stock": nuevo_stock}}
        )
        return resultado.modified_count > 0

    def eliminar_item(self, id_item):
        # Borra el documento completo de la base de datos
        resultado = self.coleccion.delete_one({"id": id_item})
        return resultado.deleted_count > 0  
    
    def obtener_siguiente_id(self):
        # Busca el ítem con el ID más alto en la base de datos
        ultimo = self.coleccion.find_one(sort=[("id", -1)])
        if ultimo and "id" in ultimo:
            return ultimo["id"] + 1
        return 1  