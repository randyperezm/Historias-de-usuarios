# Programa para registrar una prenda en una tienda de ropa

print("Sistema de registro - Tienda de ropa")

# Entrada de datos
nombre = input("Ingrese el nombre de la prenda: ")

# Validación del precio
while True:
    try:
        precio = float(input("Ingrese el precio de la prenda: "))
        break
    except ValueError:
        print("Error: Ingrese un precio válido.")

# Validación de cantidad
while True:
    try:
        cantidad = int(input("Ingrese la cantidad disponible: "))
        break
    except ValueError:
        print("Error: Ingrese una cantidad válida.")

# Procesamiento
costo_total = precio * cantidad

# Salida
print("\n--- Resumen del producto ---")
print("Prenda:", nombre)
print("Precio:", precio)
print("Cantidad:", cantidad)
print("Costo total aproximado:", costo_total)