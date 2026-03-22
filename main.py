import os
from modelos import Producto, Servicio
from inventario import Inventario

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def pausar():
    input("\nPresione ENTER para continuar...")

def menu():
    mi_tienda = Inventario()

    while True:
        limpiar_pantalla()
        print("=============================================")
        print("            POS BIKE-SHOP LAUTARO")
        print("=============================================")
        print("1. Ver Catálogo Completo")
        print("2. Buscar Producto/Servicio")
        print("3. Realizar Venta / Agendar Mantención")
        print("4. Ver Cierre de Caja")
        print("5. Administrar Inventario")
        print("6. Salir")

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
                    if isinstance(item, Producto):
                        print(f"\n▶ Producto: {item.nombre} | Precio: ${item.precio}")
                        cantidad = int(input("¿Cuántas unidades desea llevar?: "))
                        
                        if cantidad <= 0:
                            print("\n❌ ERROR: La cantidad debe ser mayor a 0.")
                        elif item.reducir_stock(cantidad):
                            total = item.precio * cantidad
                            mi_tienda.actualizar_stock_db(item.id, item.stock)
                            
                            detalle = f"{cantidad}x {item.nombre}"
                            mi_tienda.registrar_venta(detalle, total)
                            
                            print(f"\n✅ VENTA REALIZADA | Total: ${total} | Quedan: {item.stock}")
                        else:
                            print(f"\n❌ ERROR: Stock insuficiente (Disponible: {item.stock})")

                    elif isinstance(item, Servicio):
                        print(f"\n▶ Servicio: {item.nombre} | Valor: ${item.precio}")
                        bici = input("Modelo/Color de la bicicleta del cliente: ")
                        
                        detalle = f"Servicio: {item.nombre} ({bici})"
                        mi_tienda.registrar_venta(detalle, item.precio)
                        
                        print(f"\n✅ SERVICIO AGENDADO | Bicicleta: {bici} | Total: ${item.precio}")
                else:
                    print("\n[!] Error: El ID ingresado no existe.")
            except ValueError:
                print("\n[!] Error: Entrada no válida.")
            pausar()

        # OPCIÓN 4: CIERRE DE CAJA
        elif opcion == "4":
            mi_tienda.mostrar_cierre_caja()
            pausar()

        # OPCIÓN 5: ADMINISTRAR INVENTARIO
        elif opcion == "5":
            limpiar_pantalla()
            print("--- ADMINISTRACIÓN DE INVENTARIO ---")
            print("1. Agregar nuevo ítem")
            print("2. Modificar precio/stock")
            print("3. Eliminar ítem")
            sub_op = input("\nSeleccione una opción: ")

            try:
                if sub_op == "1":
                    tipo = input("¿Es Producto (P) o Servicio (S)?: ").strip().upper()
                    
                    if tipo not in ["P", "S"]:
                        print("\n❌ Error: Opción no válida. Debe ingresar P o S.")
                    else:
                        # ¡MAGIA AUTOMÁTICA! El sistema calcula el ID solo
                        id_nuevo = mi_tienda.obtener_siguiente_id()
                        
                        nombre = input("Nombre: ").strip()
                        
                        if not nombre:
                            print("\n❌ Error: El nombre del ítem no puede quedar vacío.")
                        else:
                            precio = int(input("Precio: "))
                            
                            if precio < 0:
                                print("\n❌ Error: El precio no puede ser un número negativo.")
                            else:
                                if tipo == "P":
                                    stock = int(input("Stock inicial: "))
                                    
                                    if stock < 0:
                                        print("\n❌ Error: El stock inicial no puede ser negativo.")
                                    else:
                                        categoria = input("Categoría: ").strip()
                                        mi_tienda.agregar_item(Producto(id_nuevo, nombre, precio, stock, categoria))
                                        print(f"\n✅ Producto agregado exitosamente. (ID Asignado: {id_nuevo})")
                                
                                elif tipo == "S":
                                    duracion = input("Duración estimada (ej. '1 hora'): ").strip()
                                    mi_tienda.agregar_item(Servicio(id_nuevo, nombre, precio, duracion))
                                    print(f"\n✅ Servicio agregado exitosamente. (ID Asignado: {id_nuevo})")
                
                elif sub_op == "2":
                    id_mod = int(input("ID del ítem a modificar: "))
                    if mi_tienda.buscar_por_id(id_mod):
                        n_precio = int(input("Nuevo precio: "))
                        n_stock = int(input("Nuevo stock (si es servicio, ingrese 0): "))
                        
                        if n_precio < 0 or n_stock < 0:
                            print("\n❌ Error: Los valores de precio y stock no pueden ser negativos.")
                        else:
                            mi_tienda.modificar_precio_stock(id_mod, n_precio, n_stock)
                            print("\n✅ Ítem actualizado correctamente.")
                    else:
                        print("\n❌ Ítem no encontrado en el sistema.")

                elif sub_op == "3":
                    id_elim = int(input("ID del ítem a eliminar: "))
                    if mi_tienda.eliminar_item(id_elim):
                        print("\n✅ Ítem eliminado del sistema.")
                    else:
                        print("\n❌ No se encontró ningún ítem con ese ID.")
                else:
                    print("\n[!] Opción no válida.")
            
            except ValueError:
                print("\n[!] Error: Asegúrese de ingresar solo números donde se pide (ID, Precio, Stock).")
            pausar()

        # OPCIÓN 6: SALIDA
        elif opcion == "6":
            print("\nCerrando sistema... ¡Buen descanso!")
            break

        else:
            print("\n[!] Opción no válida, intente de nuevo.")
            pausar()

if __name__ == "__main__":
    menu()