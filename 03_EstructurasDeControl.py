# ESTRUCTURAS CONDICIONALES
print('-------------------------------------------------------------------CONDICIONALES---------------------------------------------------------------------------')
"""IF"""
print('IF')
edad = 18
if edad >= 18:
   print ("Eres mayor de edad.")

"""IF-ELSE"""
print('IF-ELSE')
edad = 15
if edad >= 18:
   print ("Eres mayor de edad.")

else:
   print ("eres menor de edad.")

"""IF-ELIF-ELSE"""
# UNA VEZ UNA SE CUMPLE LAS DEMAS NO SERAN EVALUADAS ASI QUE HAY QUE TENER CUIDADO CON EL ORDEN 
print('IF-ELIF-ELSE')
calificacion = 85


if calificacion >= 90:
   print ("Excelente")

elif calificacion >= 80:
   print ("Muy bueno")

elif calificacion >= 70:
   print ("Bueno")

else:
   print ("Necesita mejorar")

# BUCLES
print('-------------------------------------------------------------------BUCLES---------------------------------------------------------------------------')
"""FOR"""
print('FOR')

frutas = ["manzana", "banana", "naranja"]


for fruta in frutas:
    print(fruta)

"""WHILE"""
contador = 0
while True:

    print(contador)
    contador += 1


    if contador == 5:
        break