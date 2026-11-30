mayor_total = 0
dia_mayor = 1

for dia in range(1, 6):
    print(f"\n--- Día {dia} ---")

    total_vendido = 0
    cantidad_ventas = 0
    hubo_venta_grande = False

    importe = float(input("Ingresa el importe (0 para cerrar el día): "))

    while importe != 0:
        if importe < 0:
            print("El importe no puede ser negativo. Intenta de nuevo.")
        else:
            total_vendido += importe
            cantidad_ventas += 1

            if importe >= 1000:
                hubo_venta_grande = True

        importe = float(input("Ingresa el importe (0 para cerrar el día): "))

    promedio = 0
    if cantidad_ventas > 0:
        promedio = total_vendido / cantidad_ventas

    if hubo_venta_grande:
        respuesta = "Sí"
    else:
        respuesta = "No"

    print(f"Cantidad de ventas: {cantidad_ventas}")
    print(f"Total vendido: ${total_vendido:,.2f}")
    print(f"Promedio por venta: ${promedio:,.2f}")
    print(f"Venta de $1,000 o más: {respuesta}")

    if total_vendido > mayor_total:
        mayor_total = total_vendido
        dia_mayor = dia

print(f"\nEl día con mayor total fue el día {dia_mayor}.")
print(f"Total de ese día: ${mayor_total:,.2f}")
