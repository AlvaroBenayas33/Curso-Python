print('-------------------------------------------------------------------Importar módulos---------------------------------------------------------------------------')
"""Importar módulos"""
import math

resultado = math.sqrt(25)
print(resultado)  # Imprime 5.0

# También podemos importar funciones específicas de un módulo utilizando la sintaxis from módulo import función.
from math import sqrt


resultado = sqrt(25)
print(resultado)  # Imprime 5.0

import random
import datetime


numero_aleatorio = random.randint(1, 10)
print(numero_aleatorio)  # Imprime un número entero aleatorio entre 1 y 10


fecha_actual = datetime.datetime.now()
print(fecha_actual)  # Imprime la fecha y hora actual
print('-------------------------------------------------------------------Creación de módulos propios---------------------------------------------------------------------------')
"""Creación de módulos propios"""

import extras.mi_modulo as mi_modulo


mi_modulo.saludar("Juan")  # Imprime "Hola, Juan!"
resultado = mi_modulo.calcular_suma(5, 3)
print(resultado)  # Imprime 8

import extras.operaciones as operaciones
import extras.utilidades as utilidades
 

resultado = operaciones.sumar(5, 3)
utilidades.imprimir_mensaje(f"El resultado de la suma es: {resultado}")


nombre = utilidades.obtener_nombre_usuario()
utilidades.imprimir_mensaje(f"Hola, {nombre}!")