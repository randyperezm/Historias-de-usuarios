# Lista donde se almacenaran los productos
inventario = []

# Funcion para agregar productos
def agregar_producto(inventario):

    nombre = input("Nombre del producto: ")
    precio = float(input("Precio: "))
    cantidad = int(input("Cantidad: "))

    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }

    inventario.append(producto)

    print("Producto agregado correctamente")


# Funcion para mostrar inventario
def mostrar_inventario(inventario):

    if len(inventario) == 0:
        print("El inventario esta vacio")
        return

    for producto in inventario:
        print("Producto:", producto["nombre"],
              "| Precio:", producto["precio"],
              "| Cantidad:", producto["cantidad"])


# Funcion para calcular estadisticas
def calcular_estadisticas(inventario):

    valor_total = 0
    cantidad_total = 0

    for producto in inventario:
        valor_total += producto["precio"] * producto["cantidad"]
        cantidad_total += producto["cantidad"]

    print("Valor total del inventario:", valor_total)
    print("Cantidad total de productos:", cantidad_total)


# Menu principal
while True:

    print("\n--- MENÚ INVENTARIO ---")
    print("1. Agregar producto")
    print("2. Mostrar inventario")
    print("3. Calcular estadisticas")
    print("4. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        agregar_producto(inventario)

    elif opcion == "2":
        mostrar_inventario(inventario)

    elif opcion == "3":
        calcular_estadisticas(inventario)

    elif opcion == "4":
        print("Saliendo del sistema...")
        break

    else:
        print("Opción inválida")