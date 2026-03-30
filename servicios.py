"""
servicios.py
Funciones para gestionar el inventario (CRUD y estadísticas)
"""

def agregar_producto(inventario, nombre, precio, cantidad):
    """Agrega un producto al inventario"""

    producto = {
        "nombre": nombre,
        "precio": precio,
        "cantidad": cantidad
    }

    inventario.append(producto)
    print("Producto agregado correctamente")


def mostrar_inventario(inventario):
    """Muestra todos los productos del inventario"""

    if len(inventario) == 0:
        print("El inventario está vacío")
        return

    for p in inventario:
        print(f"Producto: {p['nombre']} | Precio: {p['precio']} | Cantidad: {p['cantidad']}")


def buscar_producto(inventario, nombre):
    """Busca un producto por nombre"""

    for p in inventario:
        if p["nombre"].lower() == nombre.lower():
            return p

    return None


def actualizar_producto(inventario, nombre, nuevo_precio=None, nueva_cantidad=None):
    """Actualiza el precio o cantidad de un producto"""

    producto = buscar_producto(inventario, nombre)

    if producto is None:
        print("Producto no encontrado")
        return

    if nuevo_precio is not None:
        producto["precio"] = nuevo_precio

    if nueva_cantidad is not None:
        producto["cantidad"] = nueva_cantidad

    print("Producto actualizado correctamente")


def eliminar_producto(inventario, nombre):
    """Elimina un producto del inventario"""

    producto = buscar_producto(inventario, nombre)

    if producto:
        inventario.remove(producto)
        print("Producto eliminado")
    else:
        print("Producto no encontrado")


def calcular_estadisticas(inventario):
    """Calcula estadísticas del inventario"""

    if not inventario:
        print("Inventario vacío")
        return

    unidades_totales = 0
    valor_total = 0

    producto_mas_caro = inventario[0]
    producto_mayor_stock = inventario[0]

    for p in inventario:

        unidades_totales += p["cantidad"]
        valor_total += p["precio"] * p["cantidad"]

        if p["precio"] > producto_mas_caro["precio"]:
            producto_mas_caro = p

        if p["cantidad"] > producto_mayor_stock["cantidad"]:
            producto_mayor_stock = p

    print("\n--- ESTADÍSTICAS ---")
    print("Unidades totales:", unidades_totales)
    print("Valor total inventario:", valor_total)
    print("Producto más caro:", producto_mas_caro["nombre"], producto_mas_caro["precio"])
    print("Producto mayor stock:", producto_mayor_stock["nombre"], producto_mayor_stock["cantidad"])