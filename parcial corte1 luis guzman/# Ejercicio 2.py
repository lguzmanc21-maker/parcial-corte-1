# Ejercicio 2

def calcular_impuesto(valor, impuesto=19):
    """
    Calcula el valor final con impuesto.
    valor: precio del producto
    impuesto: porcentaje de impuesto (por defecto 19%)
    """
    total = valor + (valor * impuesto / 100)
    return total


total_compra = 0

for i in range(3):
    precio = float(input(f"Ingrese el precio del producto {i+1}: "))
    total_compra += calcular_impuesto(precio)

print("Total a pagar con impuesto:", total_compra)