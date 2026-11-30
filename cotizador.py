
# COTIZADOR

n1 = input("Producto 1: ")
p1 = float(input("Precio: $"))
c1 = int(input("Cantidad: "))

n2 = input("Producto 2: ")
p2 = float(input("Precio: $"))
c2 = int(input("Cantidad: "))

n3 = input("Producto 3: ")
p3 = float(input("Precio: $"))
c3 = int(input("Cantidad: "))

s1 = p1 * c1
s2 = p2 * c2
s3 = p3 * c3

st = s1 + s2 + s3
iva = st * 0.16
t = st + iva

print("Producto:", n1, "Subtotal: $", s1)
print("Producto:", n2, "Subtotal: $", s2)
print("Producto:", n3, "Subtotal: $", s3)
print("Subtotal general: $", st)
print("IVA: $", iva)
print("Total: $", t)

