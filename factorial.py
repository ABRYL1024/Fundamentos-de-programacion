def calcular_factorial(numero):
    total = 1

    for multiplicador in range(1, numero + 1):
        total = total * multiplicador

    return total


valor = 5
respuesta = calcular_factorial(valor)
print(f"El factorial de {valor} es {respuesta}")