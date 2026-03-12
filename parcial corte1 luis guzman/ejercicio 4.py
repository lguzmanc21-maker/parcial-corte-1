# Ejercicio 4

try:
    saldo = int(input("Ingrese el saldo inicial: "))
    retiro = int(input("Ingrese el monto a retirar: "))

    if retiro < 0:
        print("Error: No se permiten valores negativos")

    elif retiro > saldo:
        print("Error: Fondos insuficientes")

    else:
        saldo_restante = saldo - retiro
        print("Retiro exitoso")
        print("Saldo restante:", saldo_restante)

except ValueError:
    print("Error: Debe ingresar un número válido")