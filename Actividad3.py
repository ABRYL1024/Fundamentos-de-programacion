total_vendido = 0 

cantidad_ventas = 0 

hubo_venta_grande = False 

  

importe = float(input("Ingresa el importe de la venta (0 para terminar): ")) 

  

while importe != 0: 

    if importe < 0: 

        print("El importe no puede ser negativo. Intenta de nuevo.") 

    else: 

        total_vendido += importe 

        cantidad_ventas += 1 

  

        if importe >= 1000: 

            hubo_venta_grande = True 

  

    importe = float(input("Ingresa el importe de la venta (0 para terminar): ")) 

  

promedio = 0 

if cantidad_ventas > 0: 

    promedio = total_vendido / cantidad_ventas 

  

if hubo_venta_grande: 

    respuesta = "Sí" 

else: 

    respuesta = "No" 

  

print("\nResumen de ventas") 

print(f"Cantidad de ventas: {cantidad_ventas}") 

print(f"Total vendido: ${total_vendido:,.2f}") 

print(f"Promedio por venta: ${promedio:,.2f}") 

print(f"Venta de $1,000 o más: {respuesta}") 
