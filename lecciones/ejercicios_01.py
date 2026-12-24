"""Ejercicios de la lección 1.

Escribe tu código debajo de cada enunciado y ejecuta el archivo
después de cada uno. Equivocarse y leer el error es parte de aprender.
"""

print("--- Ejercicio 1 ---")
# Crea una variable "nombre" con tu nombre y otra "ciudad" con tu ciudad.
nombre = "Erik"
ciudad = "México"
# Muestra: Me llamo ... y vivo en ...
print(f"Me llamo {nombre} y vivo en {ciudad}")


print("--- Ejercicio 2 ---")
# Crea las variables "ancho" (4) y "alto" (3).
ancho = 4
alto = 3
# Calcula el área de un rectángulo (ancho por alto) y muéstrala.
area = ancho * alto
print (f"El área es {area}")
# Resultado esperado: El área es 12


print("--- Ejercicio 3 ---")
# Compras 2 cuadernos de 3.5 y 1 lápiz de 1.25.
cuaderno = 3.5
lapiz = 1.25
compras = 2 * cuaderno + lapiz
# Guarda cada dato en una variable, calcula el total y muéstralo.
print(f"total: {compras}")
# Resultado esperado: Total: 8.25


print("--- Ejercicio 4 ---")
# Antes de ejecutar, piensa qué pasará al sumar dos textos: "5" + "5"
# Después compruébalo con print() y escribe en un comentario por qué ocurre.

suma_texto = "5" + "5"
print(f"{suma_texto}")
## al sumar dos string realiza la concatenacion
print(f"{"5" *3}")
print(f"{int("5") +3}")