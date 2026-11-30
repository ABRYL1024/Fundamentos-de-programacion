# Constantes
RENTA_AUDITORIO = 2500.00
PRECIO_SNACK_POR_ASISTENTE = 45.50
TASA_IVA = 0.16
MINIMO_ASISTENTES = 30

# Entrada
nombre_evento = input("Escribe el nombre del evento: ")
cantidad_asistentes = int(input("Escribe la cantidad de asistentes: "))
precio_boleto = float(input("Escribe el precio del boleto en pesos: "))

# Proceso
subtotal_snacks = cantidad_asistentes * PRECIO_SNACK_POR_ASISTENTE
iva_snacks = subtotal_snacks * TASA_IVA
ingresos_boletos = cantidad_asistentes * precio_boleto
costo_total = RENTA_AUDITORIO + subtotal_snacks + iva_snacks
ganancia_neta = ingresos_boletos - costo_total
es_rentable = (ganancia_neta > 0) and (cantidad_asistentes >= MINIMO_ASISTENTES)

# Salida
print("Evento:", nombre_evento)
print("Costo total en pesos:", costo_total)
print("Ganancia neta en pesos:", ganancia_neta)
print("¿Es rentable?", es_rentable)
