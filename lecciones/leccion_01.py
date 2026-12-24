"""Lección 1: mostrar texto, variables y tipos de datos.

Lee cada parte, ejecuta el archivo y compara el código con lo que aparece.
"""

# Lo que va después de # es un comentario: Python lo ignora.

# 1. print() muestra algo en la pantalla.
print("Hola, Python")

# 2. Una variable es un nombre que guarda un valor.
#    El signo = significa "guarda esto aquí".
producto = "Café"      # str: texto, siempre entre comillas
cantidad = 3           # int: número entero
precio = 2.5           # float: número con decimales (con punto, no coma)
hay_stock = True       # bool: solo puede ser True o False

# 3. type() dice de qué tipo es un valor.
print(type(producto))
print(type(cantidad))
print(type(precio))
print(type(hay_stock))

# 4. Con los números puedes hacer cuentas: +  -  *  /
total = cantidad * precio

# 5. Una f-string mezcla texto y variables: f antes de las comillas
#    y cada variable entre llaves {}.
print(f"{cantidad} x {producto} = {total}")

# 6. Una variable puede cambiar de valor.
cantidad = cantidad + 1
print(f"Ahora hay {cantidad}")
