print('-------------------------------------------------------------------Errores comunes en Python---------------------------------------------------------------------------')
"""Errores comunes en Python"""

"""Error de sintaxis (SyntaxError)

def mi_funcion() # Falta los dos puntos
 print("Hola")

"""
"""Error de nombre (NameError)

print(variable_no_definida)


"""
"""Error de tipo (TypeError)

resultado = 5 + "10"

"""
"""Error de índice (IndexError)
lista = [1, 2, 3]
print(lista[3])  # El índice 3 está fuera del rango

"""
print('-------------------------------------------------------------------Manejo de excepciones---------------------------------------------------------------------------')
"""Manejo de excepciones"""
print('TRY')
# El bloque try contiene el código que puede generar una excepción. Si ocurre una excepción dentro del bloque try, el flujo de ejecución se transfiere al bloque except correspondiente.
try:
    # Código que puede generar una excepción
    resultado = 10 / 0  # División por cero
    print(resultado)
except ZeroDivisionError:
    print("Error: División por cero")

print('EXCEPT')
# El bloque except especifica el tipo de excepción que se desea capturar y manejar
try:
    # Código que puede generar una excepción
    resultado = 10 / 0  # División por cero
    print(resultado)
except ZeroDivisionError:
    print("Error: División por cero")
except ValueError:
    print("Error: Valor inválido")

print('FINALLY')
# El bloque finally es opcional y se ejecuta siempre, independientemente de si ocurrió una excepción o no. Se utiliza comúnmente para realizar tareas de limpieza o liberación de recursos.
try:
    # Código que puede generar una excepción
    archivo = open("archivo.txt", "r")
    # Realizar operaciones con el archivo
except FileNotFoundError:
    print("Error: Archivo no encontrado")
finally:
    archivo.close()  # Cerrar el archivo siempre, incluso si ocurre una excepción

print('-------------------------------------------------------------------Excepciones personalizadas---------------------------------------------------------------------------')
"""Excepciones personalizadas"""
#Para crear una excepción personalizada, debes crear una clase que herede de la clase base Exception o de una de sus subclases.
def funcion():
    # Código que puede generar una excepción personalizada
    if condicion:
        raise Exception("Descripción del error")

#En este ejemplo, se define una función llamada funcion(). Dentro de la función, se verifica una condición y, si se cumple, se genera una excepción utilizando la declaración raise. En lugar de crear una clase personalizada, se utiliza directamente la clase base Exception para generar la excepción.
try:
    funcion()
except Exception as e:
    print(f"Error: {str(e)}")