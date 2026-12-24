"""Lección 2: pedir datos con input() y tomar decisiones con if.

Ejecuta el archivo varias veces con respuestas distintas
y observa cómo cambia el resultado.
"""

# 1. input() hace una pregunta y espera a que escribas y pulses Enter.
nombre = input("¿Cómo te llamas? ")
print(f"Hola, {nombre}")

# 2. input() SIEMPRE devuelve texto (str). Para hacer cuentas hay que
#    convertirlo: int() para enteros, float() para decimales.
edad = int(input("¿Cuántos años tienes? "))
print(f"El próximo año tendrás {edad + 1}")

# 3. Una comparación da True o False:
#    ==  igual a          !=  distinto de
#    >   mayor que        <   menor que
#    >=  mayor o igual    <=  menor o igual
#    Ojo: = guarda un valor, == compara dos valores.
print(edad >= 18)

# 4. if ejecuta un bloque solo si la condición es True.
#    Los dos puntos (:) abren el bloque y los 4 espacios de sangría
#    indican qué líneas están dentro.
if edad >= 18:
    print("Eres mayor de edad")
else:
    print("Eres menor de edad")

# 5. elif añade más casos. Python los revisa de arriba abajo
#    y solo ejecuta el primero que se cumple.
if edad < 13:
    print("Entrada infantil")
elif edad < 65:
    print("Entrada general")
else:
    print("Entrada con descuento")

# 6. and exige que se cumplan las dos condiciones; or, al menos una.
tiene_boleto = input("¿Tienes boleto? (si/no) ")
if edad >= 18 and tiene_boleto == "si":
    print("Puedes pasar")
else:
    print("No puedes pasar")
