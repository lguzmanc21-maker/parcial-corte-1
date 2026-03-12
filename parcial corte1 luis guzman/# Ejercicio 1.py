# Ejercicio 1

numero = int(input("Ingrese un número entero positivo: "))

tabla_mas_larga = 0
numero_tabla = 0

for i in range(1, numero + 1):
    print("\nTabla del", i)

    contador = 0

    for j in range(1, 11):
        print(i, "x", j, "=", i*j)
        contador += 1

    # verificar si esta tabla es la más larga
    if contador >= tabla_mas_larga:
        tabla_mas_larga = contador
        numero_tabla = i

print("\nLa tabla más larga generada fue la del número:", numero_tabla)
print("Cantidad de operaciones:", tabla_mas_larga)