"""
app.py
Programa principal del sistema de inventario
"""

from servicios import *
from archivos import *


inventario = []


while True:

    print("\n--- MENÚ INVENTARIO ---")
    print("1. Agregar producto")
    print("2. Mostrar inventario")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Estadísticas")
    print("7. Guardar CSV")
    print("8. Cargar CSV")
    print("9. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":

        nombre = input("Nombre: ")

        try:
            precio = float(input("Precio: "))
            cantidad = int(input("Cantidad: "))

            if precio < 0 or cantidad < 0:
                print("Valores no pueden ser negativos")
                continue

            agregar_producto(inventario, nombre, precio, cantidad)

        except ValueError:
            print("Entrada inválida")


    elif opcion == "2":

        mostrar_inventario(inventario)


    elif opcion == "3":

        nombre = input("Nombre del producto a buscar: ")

        producto = buscar_producto(inventario, nombre)

        if producto:
            print(producto)
        else:
            print("Producto no encontrado")


    elif opcion == "4":

        nombre = input("Producto a actualizar: ")

        try:
            precio = input("Nuevo precio (enter para omitir): ")
            cantidad = input("Nueva cantidad (enter para omitir): ")

            precio = float(precio) if precio else None
            cantidad = int(cantidad) if cantidad else None

            actualizar_producto(inventario, nombre, precio, cantidad)

        except ValueError:
            print("Datos inválidos")


    elif opcion == "5":

        nombre = input("Producto a eliminar: ")
        eliminar_producto(inventario, nombre)


    elif opcion == "6":

        calcular_estadisticas(inventario)


    elif opcion == "7":

        ruta = input("Ruta del archivo CSV: ")
        guardar_csv(inventario, ruta)


    elif opcion == "8":

        ruta = input("Ruta del archivo CSV: ")
        nuevos = cargar_csv(ruta)

        if nuevos:
            decision = input("¿Sobrescribir inventario actual? (S/N): ")

            if decision.lower() == "s":
                inventario = nuevos
                print("Inventario reemplazado")

            else:

                for nuevo in nuevos:

                    existente = buscar_producto(inventario, nuevo["nombre"])

                    if existente:
                        existente["cantidad"] += nuevo["cantidad"]
                        existente["precio"] = nuevo["precio"]

                    else:
                        inventario.append(nuevo)

                print("Inventario fusionado")


    elif opcion == "9":

        print("Saliendo del sistema...")
        break


    else:

        print("Opción inválida")