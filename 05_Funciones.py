print('-------------------------------------------------------------------Definición y llamada de funciones---------------------------------------------------------------------------')
"""Definición y llamada de funciones"""
def saludo(): # aqui se define la funcion
    print("¡Hola, mundo!")


saludo()  # aqui se llama a la funcion

print('-------------------------------------------------------------------Parámetros y argumentos---------------------------------------------------------------------------')
"""Parámetros y argumentos"""
def saludo(nombre): #aqui se crea una funcion que acepta parametros
    print(f"¡Hola, {nombre}!")

saludo("Juan")  # aqui se llama a la funcion y se le pasa el parametro 
saludo("María")  # Imprime "¡Hola, María!"

print('-------------------------------------------------------------------Valores de retorno---------------------------------------------------------------------------')
"""Valores de retorno"""
def suma(a, b): # aqui se crea la funcion que espera dos parametros 
    return a + b


resultado = suma(3, 4) # aqui se guarda el valor de la funcion pasandole los parametros y devuelve el resultado
print(resultado)  # Imprime 7

print('-------------------------------------------------------------------Funciones anónimas (lambda)---------------------------------------------------------------------------')
"""Funciones anónimas (lambda)"""

cuadrado = lambda x: x ** 2 #esta línea crea una función que toma un número y devuelve su cuadrado la variable desaparece cuando se sale del ambito en el que fue creado o se sobreescribe
print(cuadrado(5))  # Imprime 25
print(cuadrado(3))  # Imprime 9

print('-------------------------------------------------------------------Alcance de las variables (local vs. global)---------------------------------------------------------------------------')
"""Alcance de las variables (local vs. global)"""

def funcion():
    variable_local = 10
    print(variable_local)  # Accesible dentro de la función


variable_global = 20


def funcion2():
    print(variable_global)  # Accesible desde cualquier lugar


funcion()  # Imprime 10
funcion2()  # Imprime 20
print(variable_global)  # Imprime 20
print(variable_local)  # Genera un error, la variable no está definida en este alcance.

print('-------------------------------------------------------------------Documentación de funciones (docstrings)---------------------------------------------------------------------------')
"""Documentación de funciones (docstrings)"""
def area_rectangulo(base, altura):
    """
    Calcula el área de un rectángulo.
    Args:
        base (float): La base del rectángulo.
        altura (float): La altura del rectángulo.
    Returns:
        float: El área del rectángulo.
    """
    return base * altura

print('-------------------------------------------------------------------Funciones con número variable de argumentos---------------------------------------------------------------------------')
"""Funciones con número variable de argumentos"""

def suma_variable(*numeros): # Python permite definir funciones que acepten un número variable de argumentos. Esto se logra utilizando el operador * antes del nombre del parámetro. 
    total = 0
    for numero in numeros:
        total += numero
    return total


print(suma_variable(1, 2, 3))  # Imprime 6
print(suma_variable(4, 5, 6, 7))  # Imprime 22