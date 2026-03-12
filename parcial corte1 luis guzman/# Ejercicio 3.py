# Ejercicio 3
def analizar_numeros(*args, **kwargs):

    pares = []
    impares = []

    # analizar cada número recibido
    for num in args:
        if num % 2 == 0:
            pares.append(num)
        else:
            impares.append(num)

    # mostrar según las opciones
    if kwargs.get("mostrar_pares", False):
        print("Números pares:", pares, "(Total:", len(pares), ")")

    if kwargs.get("mostrar_impares", False):
        print("Números impares:", impares, "(Total:", len(impares), ")")


# -------- INGRESAR VALORES --------

numeros = []

print("Ingrese números enteros (escriba 'fin' para terminar)")

while True:
    valor = input("Número: ")

    if valor.lower() == "fin":
        break

    numeros.append(int(valor))


# llamar la función con los números ingresados
analizar_numeros(*numeros, mostrar_pares=True, mostrar_impares=True)