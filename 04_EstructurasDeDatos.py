print('-------------------------------------------------------------------Listas---------------------------------------------------------------------------')
#  ordenada y mutable
"""Creacion y acceso"""
print('Creacion y acceso')
frutas = ["manzana", "banana", "naranja"]

print(frutas[0])  # Imprime "manzana"
print(frutas[1])  # Imprime "banana"
print(frutas[2])  # Imprime "naranja"
#tambien se puede acceder desde el final usando indices negativos
print(frutas[-1])  # Imprime "naranja"
print(frutas[-2])  # Imprime "banana"
print(frutas[-3])  # Imprime "manzana"

"""Metodos de listas"""
print('Metodos de listas')

frutas.append("pera")
print(frutas)  # Imprime ["manzana", "banana", "naranja", "pera"]

frutas.insert(1, "uva")
print(frutas)  # Imprime ["manzana", "uva", "banana", "naranja", "pera"]

frutas.remove("banana")
print(frutas)  # Imprime ["manzana", "uva", "naranja", "pera"]

fruta_eliminada = frutas.pop(2)
print(frutas)  # Imprime ["manzana", "uva", "pera"]
print(fruta_eliminada)  # Imprime "naranja"

frutas.sort()
print(frutas)  # Imprime ["manzana", "pera", "uva"]

frutas.reverse()
print(frutas)  # Imprime ["uva", "pera", "manzana"]

"""Listas de comprension"""
print('listas de comprension')

numeros = [1, 2, 3, 4, 5]
cuadrados = [x ** 2 for x in numeros if x % 2 == 0] # lista rellena de los x en numeros que sean divisibles entre dos con resto cero al cuadrado
print(cuadrados)  # Imprime [4, 16]

print('-------------------------------------------------------------------Tuplas---------------------------------------------------------------------------')
"""Creacion y acceso"""
#ordenada pero inmutable
print('Creacion y acceso')
punto = (3, 4)

print(punto[0])  # Imprime 3
print(punto[1])  # Imprime 4

"""Metodos de tuplas"""
print('Metodos de tuplas')

mi_tupla = (1, 2, 3, 2, 4, 2)


print (mi_tupla.index(2))   # Salida: 1
print (mi_tupla.index(2, 2))   #Salida: 3
print (mi_tupla.index(2, 2, 4))   #Salida: 3

print('-------------------------------------------------------------------Diccionarios---------------------------------------------------------------------------')
"""Creacion y acceso"""
# para claves-valor
print('Creacion y acceso')

persona = {"nombre": "Juan", "edad": 25, "ciudad": "Madrid"}
print(persona["nombre"])  # Imprime "Juan"
print(persona["edad"])    # Imprime 25
print(persona["ciudad"])  # Imprime "Madrid"

"""Metodos de diccionarios"""
print('Metodos de diccionarios')
print(persona.keys())    # Imprime dict_keys(["nombre", "edad", "ciudad"])
print(persona.values())  # Imprime dict_values(["Juan", 25, "Madrid"])
print(persona.items())   # Imprime dict_items([("nombre", "Juan"), ("edad", 25), ("ciudad", "Madrid")])

persona.update({"profesion": "Ingeniero"})
print(persona)  # Imprime {"nombre": "Juan", "edad": 25, "ciudad": "Madrid", "profesion": "Ingeniero"}

print('-------------------------------------------------------------------Conjuntos---------------------------------------------------------------------------')
"""Creacion y operaciones basicas"""
# no ordenado
print('Creacion y operaciones basicas')
frutas = {"manzana", "banana", "naranja"}
numeros = set([1, 2, 3, 4, 5])

conjunto1 = {1, 2, 3}
conjunto2 = {3, 4, 5}

union = conjunto1 | conjunto2
print(union)  # Imprime {1, 2, 3, 4, 5}

interseccion = conjunto1 & conjunto2
print(interseccion)  # Imprime {3}

diferencia = conjunto1 - conjunto2
print(diferencia)  # Imprime {1, 2}

diferencia_simetrica = conjunto1 ^ conjunto2
print(diferencia_simetrica)  # Imprime {1, 2, 4, 5}

"""Metodos de conjuntos"""
print('Metodos de conjuntos')
frutas.add("pera")
print(frutas)  # Imprime {"manzana", "banana", "naranja", "pera"}

frutas.remove("banana")
print(frutas)  # Imprime {"manzana", "naranja", "pera"}

frutas.discard("uva")
print(frutas)  # Imprime {"manzana", "naranja", "pera"}

frutas.clear()
print(frutas)  # Imprime set()