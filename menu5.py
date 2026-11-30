# CÓDIGO 5 - MENÚ DE ACTIVIDADES


def cotizador():
    print("\n--- COTIZADOR ---")

    total = 0

    for numero in range(1, 4):
        nombre = input(f"\nNombre del producto {numero}: ")
        precio = float(input("Precio unitario: $"))
        cantidad = int(input("Cantidad: "))

        subtotal = precio * cantidad
        total += subtotal

        print(f"Subtotal de {nombre}: ${subtotal:.2f}")

    print(f"\nTotal de la cotización: ${total:.2f}")


def tarifas_museo():
    print("\n--- TARIFAS DEL MUSEO ---")

    edad = int(input("¿Cuántos años tiene el visitante? "))

    if edad < 0:
        print("La edad debe ser 0 o mayor.")
        return

    if edad < 12:
        precio = 40
    elif edad < 60:
        precio = 100
        estudiante = input("¿Es estudiante? (sí/no): ").strip().lower()

        if estudiante in ("sí", "si"):
            precio *= 0.75
        elif estudiante != "no":
            print("La respuesta debe ser sí o no.")
            return
    else:
        precio = 60

    print(f"Precio de la entrada: ${precio:.2f}")


def registro_ventas():
    print("\n--- REGISTRO DE VENTAS ---")

    mayor_total = None
    dias_mayor_venta = []

    for dia in range(1, 6):
        print(f"\nDía {dia}")
        numero_ventas = int(input("¿Cuántas ventas vas a registrar? "))

        if numero_ventas < 0:
            print("El número de ventas debe ser 0 o mayor.")
            return

        total_dia = 0

        for venta in range(1, numero_ventas + 1):
            print(f"\nVenta {venta}")
            precio = float(input("Precio unitario: $"))
            cantidad = int(input("Cantidad vendida: "))

            total_dia += precio * cantidad

        print(f"Total del día {dia}: ${total_dia:.2f}")

        if mayor_total is None or total_dia > mayor_total:
            mayor_total = total_dia
            dias_mayor_venta = [dia]
        elif total_dia == mayor_total:
            dias_mayor_venta.append(dia)

    if len(dias_mayor_venta) == 1:
        print(f"\nDía con mayor venta: {dias_mayor_venta[0]}")
    else:
        dias = ", ".join(str(dia) for dia in dias_mayor_venta)
        print(f"\nDías empatados con la mayor venta: {dias}")

    print(f"Mayor total registrado: ${mayor_total:.2f}")


def calcular_consumo(lectura_anterior, lectura_actual):
    return lectura_actual - lectura_anterior


def calcular_importe(consumo):
    tarifa = 2.50
    cuota_fija = 40
    return consumo * tarifa + cuota_fija


def clasificar_consumo(consumo):
    if 1 <= consumo <= 30:
        return "Bajo"
    elif 30 < consumo <= 65:
        return "Medio"
    elif 65 < consumo <= 100:
        return "Alto"
    else:
        return "Fuera de rango"


def mostrar_recibo(lectura_anterior, lectura_actual, consumo, importe, clasificacion):
    print("\n--- RECIBO DE ELECTRICIDAD ---")
    print(f"Lectura anterior: {lectura_anterior:g} kWh")
    print(f"Lectura actual: {lectura_actual:g} kWh")
    print(f"Consumo: {consumo:g} kWh")
    print(f"Clasificación: {clasificacion}")
    print(f"Importe a pagar: ${importe:.2f}")


def consumo_electricidad():
    print("\n--- CONSUMO DE ELECTRICIDAD ---")

    lectura_anterior = float(input("Lectura anterior en kWh: "))
    lectura_actual = float(input("Lectura actual en kWh: "))

    if lectura_anterior < 0 or lectura_actual < lectura_anterior:
        print("Revisa las lecturas. La actual debe ser igual o mayor que la anterior.")
        return

    consumo = calcular_consumo(lectura_anterior, lectura_actual)
    importe = calcular_importe(consumo)
    clasificacion = clasificar_consumo(consumo)

    mostrar_recibo(lectura_anterior, lectura_actual, consumo, importe, clasificacion)


def menu_principal():
    while True:
        print("\n--- CÓDIGO 5 | MENÚ PRINCIPAL ---")
        print("1. Cotizador")
        print("2. Tarifas de museo")
        print("3. Registro de ventas")
        print("4. Consumo de electricidad")
        print("0. Salir")

        opcion = input("Elige una opción: ").strip()

        try:
            if opcion == "1":
                cotizador()
            elif opcion == "2":
                tarifas_museo()
            elif opcion == "3":
                registro_ventas()
            elif opcion == "4":
                consumo_electricidad()
            elif opcion == "0":
                print("Programa terminado.")
                break
            else:
                print("Opción inválida. Elige 1, 2, 3, 4 o 0.")
        except ValueError:
            print("Dato inválido. Escribe un número cuando se te pida e inicia de nuevo la actividad.")


if __name__ == "__main__":
    menu_principal()
    