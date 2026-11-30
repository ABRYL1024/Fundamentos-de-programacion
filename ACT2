print("Sistema de tarifas del museo")

try:
    edad = int(input("¿Cuál es tu edad? "))
except ValueError:
    print("Escribe la edad en años completos, por ejemplo, 20.")
else:
    if edad < 0:
        print("La edad debe ser de 0 años o más.")
    else:
        estudiante = input("¿Eres estudiante? (sí/no): ").strip().lower()

        if estudiante != "sí" and estudiante != "si" and estudiante != "no":
            print("Responde sí o no.")
        else:
            if edad < 12:
                precio = 40
            elif edad < 60:
                precio = 100
            else:
                precio = 60

            if 12 <= edad < 60 and (estudiante == "sí" or estudiante == "si"):
                descuento = precio * 0.25
                precio = precio - descuento

            print(f"El precio final de la entrada es ${precio:.2f}")
            