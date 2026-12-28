"""Lección 3: repetir acciones con for y while.

Antes de ejecutar cada parte, intenta adivinar qué mostrará.
"""

# 1. for repite un bloque. range(5) genera 0, 1, 2, 3, 4:
#    empieza en 0 y NO incluye el 5.
print("--- 1. range(5) ---")
for numero in range(5):
    print(numero)

# 2. range(inicio, fin) empieza donde quieras. El fin tampoco se incluye.
print("--- 2. range(1, 6) ---")
for numero in range(1, 6):
    print(f"{numero} x 2 = {numero * 2}")

# 3. Acumulador: una variable que empieza en 0 antes del bucle
#    y crece en cada vuelta. suma += numero es igual a suma = suma + numero.
print("--- 3. Acumulador ---")
suma = 0
for numero in range(1, 5):
    suma += numero
    print(f"Sumo {numero}, llevo {suma}")
print(f"Total: {suma}")  # sin sangría: se ejecuta una vez, al terminar

# 4. while repite MIENTRAS la condición sea True.
#    Algo dentro del bloque debe cambiar o no terminará nunca.
#    Si eso ocurre, pulsa Ctrl + C en la terminal para detenerlo.
print("--- 4. while ---")
cuenta = 3
while cuenta > 0:
    print(cuenta)
    cuenta -= 1
print("¡Despegue!")

# 5. while sirve cuando no sabes cuántas vueltas habrá,
#    por ejemplo, hasta que el usuario responda bien.
print("--- 5. Preguntar hasta acertar ---")
clave = input("Escribe la palabra python: ")
while clave != "python":
    print("No es correcto")
    clave = input("Inténtalo de nuevo: ")
print("¡Correcto!")

# 6. :.2f muestra un número con dos decimales.
print("--- 6. Dos decimales ---")
precio = 19.99
cantidad = 3
total = precio * cantidad
print(f"Total: {total:.2f}")
