"""Ejercicios de la lección 2.

Escribe tu código debajo de cada enunciado y ejecuta el archivo
después de cada uno. Prueba siempre con varios valores.
"""

print("--- Ejercicio 1 ---")
# Pide un número entero y muestra su doble.
numero = int(input("Introduce un número entero: "))
# Ejemplo: si escribes 7, muestra: El doble es 14
print(f"el doble es. {numero * 2}")


print("--- Ejercicio 2 ---")
# Pide una temperatura (puede tener decimales).
temperatura = float(input("Introduce temperatura: "))
# Si es mayor que 30, muestra: Hace calor
if temperatura > 30:
    print("Hace calor")
# Si no, muestra: No hace calor
else:
    print("no hace calor")
# Prueba con 35, con 20.5 y con 30.


print("--- Ejercicio 3 ---")
# Pide una calificación de 0 a 10 y muestra:
calificacion = float(input("Calificación: "))
#   9 o más          -> Excelente
if calificacion >= 9:
    print("Excelente👌")
#   de 6 a menos de 9 -> Aprobado
elif calificacion >= 6 and calificacion < 9:
    print("Aprobado 😒")
#   menos de 6       -> Reprobado
elif calificacion < 6:
    print("Reprobado: 🤦‍♂️")
# Prueba con 9, 6 y 5.9.


print("--- Ejercicio 4 ---")
# Una tienda hace 10 % de descuento si la compra es de 500 o más.
# Pide el precio de un producto y la cantidad, calcula el total,
precio = float(input("Precio del producto: "))
cantidad = int(input("Cantidad de productos: "))
total = precio * cantidad
if total >= 500:
    print(f"total: {total - (total*.10)}")
else:
    print(f"total: {total}")
# aplica el descuento si corresponde y muestra el total a pagar.
# Guarda cada dato en su propia variable, también el descuento.
# Ejemplo: precio 100 y cantidad 6 -> Total a pagar: 540.0
# Ejemplo: precio 100 y cantidad 2 -> Total a pagar: 200.0

