productos = []

# Ingreso de productos
while True:
    nombre = input("Nombre del producto (fin para terminar): ")

    if nombre.lower() == "fin":
        break

    try:
        precio = float(input("Precio del producto: "))
    except ValueError:
        print("Debe ingresar un número válido")
        continue

    productos.append({"nombre": nombre, "precio": precio})


# Si no se ingresaron productos
if len(productos) == 0:
    print("No se ingresaron productos")
else:

    # Total de productos
    total = len(productos)

    # Suma de precios
    suma = 0
    for p in productos:
        suma += p["precio"]

    promedio = suma / total

    # Producto más caro y más barato
    caro = productos[0]
    barato = productos[0]

    for p in productos:
        if p["precio"] > caro["precio"]:
            caro = p

        if p["precio"] < barato["precio"]:
            barato = p

    # Ordenar productos
    ordenados = sorted(productos, key=lambda x: x["precio"], reverse=True)

    # Reporte
    print("\n--- REPORTE ---")
    print("Total productos:", total)
    print("Precio promedio:", promedio)
    print("Producto más caro:", caro["nombre"], "-", caro["precio"])
    print("Producto más barato:", barato["nombre"], "-", barato["precio"])

    print("\nProductos ordenados (de mayor a menor):")
    for p in ordenados:
        print(p["nombre"], "-", p["precio"])