def calcular_consumo(lectura_anterior, lectura_actual):
    """Recibe dos lecturas en kWh y devuelve la diferencia en kWh."""
    return lectura_actual - lectura_anterior


def calcular_importe(consumo):
    """Recibe el consumo en kWh y devuelve el importe a pagar en pesos."""
    tarifa = 2.50
    cuota_fija = 40
    return consumo * tarifa + cuota_fija

def clasificar_consumo(consumo):
    """Recibe el consumo en kWh y devuelve su clasificación."""
    if 1 <= consumo <= 30:
        return "Bajo"
    elif 30 < consumo <= 65:
        return "Medio"
    elif 65 < consumo <= 100:
        return "Alto"
    else:
        return "Fuera de rango"


def mostrar_recibo(lectura_anterior, lectura_actual, consumo, importe, clasificacion):
    """Recibe las lecturas, el consumo y el importe. Imprime el recibo y devuelve None."""
    print("\n--- RECIBO DE ELECTRICIDAD ---")
    print(f"Lectura anterior: {lectura_anterior:.2f} kWh")
    print(f"Lectura actual:   {lectura_actual:.2f} kWh")
    print(f"Consumo:          {consumo:.2f} kWh")
    print(f"Clasificación:    {clasificacion}")
    print(f"Importe a pagar:  ${importe:.2f} pesos")


lectura_anterior = float(input("Ingresa la lectura anterior en kWh: "))
lectura_actual = float(input("Ingresa la lectura actual en kWh: "))

if lectura_actual < lectura_anterior:
    print("Error: la lectura actual no puede ser menor que la anterior.")
else:
    consumo = calcular_consumo(lectura_anterior, lectura_actual)
    importe = calcular_importe(consumo)
    clasificacion = clasificar_consumo(consumo)
    mostrar_recibo(lectura_anterior, lectura_actual, consumo, importe, clasificacion)




