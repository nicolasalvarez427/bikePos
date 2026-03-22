import os
from modelos import Producto, Servicio
from inventario import Inventario

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def pausar():
    input("\nPresione ENTER para continuar...")

def menu():
    # Inicializamos la tienda
    mi_tienda = Inventario()
    
    # Datos de prueba (viajarán a MongoDB si no existen)
    mi_tienda.agregar_item(Producto(1, "MTB Trek Marlin", 550000, 5, "Bicicletas"))
    mi_tienda.agregar_item(Producto(2, "Casco Oxford", 35000, 10, "Accesorios"))
    mi_tienda.agregar_item(Servicio(3, "Mantención Básica", 25000, "1 hora"))

    while True:
        limpiar_pantalla()
        print("=============================================")
        print("            POS BIKE-SHOP LAUTARO")
        print("=============================================")
        print("1. Ver Catálogo Completo")
        print("2. Buscar Producto/Servicio")
        print("3. Realizar Venta / Agendar Mantención")
        print("4. Ver Cierre de Caja")
        print("5. Salir")

        opcion = input("\nSeleccione una opción: ")

        # OPCIÓN 1: MOSTRAR TODO
        if opcion == "1":
            mi_tienda.mostrar_todo()
            pausar()

        # OPCIÓN 2: BÚSQUEDA DETALLADA
        elif opcion == "2":
            try:
                id_buscado = int(input("Ingrese el ID a consultar: "))
                item = mi_tienda.buscar_por_id(id_buscado)
                if item:
                    print("\n" + "-" * 30)
                    if isinstance(item, Producto):
                        print(f"TIPO: PRODUCTO\nNombre: {item.nombre}\nStock: {item.stock}\nPrecio: ${item.precio}")
                    else:
                        print(f"TIPO: SERVICIO\nNombre: {item.nombre}\nDuración: {item.duracion_estimada}\nValor: ${item.precio}")
                    print("-" * 30)
                else:
                    print("\n[!] Error: ID no encontrado.")
            except ValueError:
                print("\n[!] Error: Por favor, ingrese un número válido.")
            pausar()

        # OPCIÓN 3: PROCESAR VENTA O SERVICIO
        elif opcion == "3":
            try:
                print("\n--- INICIAR TRANSACCIÓN ---")
                id_buscado = int(input("Ingrese el ID del item: "))
                item = mi_tienda.buscar_por_id(id_buscado)

                if item:
                    # Lógica para Productos
                    if isinstance(item, Producto):
                        print(f"\n▶ Producto: {item.nombre}")
                        print(f"▶ Precio Unitario: ${item.precio}")
                        cantidad = int(input("¿Cuántas unidades desea llevar?: "))
                        
                        # NUEVA VALIDACIÓN: Evitar números negativos o ceros
                        if cantidad <= 0:
                            print("\n❌ ERROR: La cantidad debe ser mayor a 0.")
                        elif item.reducir_stock(cantidad):
                            total = item.precio * cantidad
                            mi_tienda.actualizar_stock_db(item.id, item.stock)
                            
                            detalle = f"{cantidad}x {item.nombre}"
                            mi_tienda.registrar_venta(detalle, total)
                            
                            print(f"\n✅ VENTA REALIZADA")
                            print(f"Total a cobrar: ${total}")
                            print(f"Quedan {item.stock} unidades en bodega.")
                        else:
                            print(f"\n❌ ERROR: Stock insuficiente (Disponible: {item.stock})")

                    # Lógica para Servicios
                    elif isinstance(item, Servicio):
                        print(f"\n▶ Servicio: {item.nombre}")
                        print(f"▶ Valor: ${item.precio}")
                        bici = input("Modelo/Color de la bicicleta del cliente: ")
                        
                        detalle = f"Servicio: {item.nombre} ({bici})"
                        mi_tienda.registrar_venta(detalle, item.precio)
                        
                        print(f"\n✅ SERVICIO AGENDADO")
                        print(f"Bicicleta: {bici}")
                        print(f"Total a cobrar: ${item.precio} | Estado: {item.estado}")
                else:
                    print("\n[!] Error: El ID ingresado no existe.")
            except ValueError:
                print("\n[!] Error: Entrada no válida.")
            pausar()

        # OPCIÓN 4: CIERRE DE CAJA
        elif opcion == "4":
            mi_tienda.mostrar_cierre_caja()
            pausar()

        # OPCIÓN 5: SALIDA
        elif opcion == "5":
            print("\nCerrando sistema... ¡Ten un excelente dia!")
            break

        else:
            print("\n[!] Opción no válida, intente de nuevo.")
            pausar()

if __name__ == "__main__":
    menu()