def identificar_estado():
    grados = float(input("Escribe la temperatura en °C: "))

    if 0 < grados < 100:
        print(f"{grados} °C: El agua está en estado LÍQUIDO.")
    elif grados <= 0:
        print(f"{grados} °C: El agua NO está en estado LÍQUIDO.")
        print("Se considera en estado SÓLIDO en este ejercicio.")
identificar_estado()        