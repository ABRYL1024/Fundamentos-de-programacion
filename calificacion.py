def revisar_calificacion():
    nota = float(input("Escribe tu calificación: "))

    print(f"Tu calificación es: {nota}")

    if nota > 80:
        print("¡Pasaste!")
    else:
        print("Reprobaste.")


revisar_calificacion()