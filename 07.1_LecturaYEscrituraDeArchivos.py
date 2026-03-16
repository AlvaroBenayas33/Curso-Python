print('-------------------------------------------------------------------Lectura de archivos---------------------------------------------------------------------------\n')
"""Lectura de archivos"""
#Para leer el contenido de un archivo, primero debemos abrirlo utilizando la función open() en modo de lectura ("r"). Luego, podemos leer el contenido del archivo utilizando métodos como read() o readlines().
archivo = open("extras/datos.txt", "r")
contenido = archivo.read()
print(contenido)
archivo.close()

print('\n\n-------------------------------------------------------------------Escritura de archivos---------------------------------------------------------------------------')
"""Escritura de archivos"""
# Para escribir datos en un archivo, lo abrimos en modo de escritura ("w") utilizando la función open(). Si el archivo no existe, se creará automáticamente. Si el archivo ya existe, su contenido se sobrescribirá.
archivo = open("extras/datos.txt", "w")
archivo.write("\n\nHola, mundo!\n\n")
archivo.close()

# En este caso, el archivo se abre utilizando la declaración with y se cierra automáticamente una vez que se sale del bloque with, incluso si ocurre una excepción.
with open("extras/datos.txt", "r") as archivo:
    contenido = archivo.read()
    print(contenido)



with open("extras/datos.txt", "w") as archivo:
    archivo.write("""Lorem ipsum dolor sit amet consectetur, adipiscing elit magna enim pretium, eros tempus vitae duis. Cum justo 
vivamus dictumst aliquam proin arcu porttitor cubilia sodales, ut vestibulum cursus velit phasellus quis feugiat
volutpat aenean tincidunt, lectus mauris sociis enim eget pretium lacinia lobortis. Dapibus diam ridiculus 
vestibulum pharetra lectus cursus nostra commodo egestas sem, praesent faucibus litora augue semper ligula 
netus odio sapien, potenti elementum nulla himenaeos arcu vehicula montes suspendisse id.

Ad aliquam nullam pellentesque potenti magna nascetur aptent tellus consequat dis platea hac, enim pretium 
vehicula elementum praesent a parturient dictum porttitor quam turpis sociosqu sem, senectus est inceptos 
laoreet ante facilisis ac mattis donec commodo sollicitudin. Pretium proin cras cubilia augue nisi tortor
malesuada tempus curabitur, nec orci primis eget justo pharetra ligula neque pellentesque luctus, parturient
venenatis habitasse etiam scelerisque condimentum faucibus sagittis. Volutpat ultrices auctor suscipit primis
sagittis metus purus proin himenaeos dis eleifend, pretium scelerisque nisi quam fringilla augue ornare
inceptos litora magna. Fames massa felis torquent cubilia gravida porta cursus risus, vitae vehicula dis nec 
tempor condimentum sapien, fermentum porttitor volutpat ornare netus lacinia quis.""")
with open("extras/datos.txt", "r") as archivo:
    print(archivo.read())