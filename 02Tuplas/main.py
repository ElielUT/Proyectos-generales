#TUPLAS
#Crear y mostrar tuplas
a = ()
print(a)
a=("Hello", "Hola", "Hallo", "Hallo")
print(a)
#mostrar un elemento de la tupla
print(a[1])

#Modificar elementos de una tupla
#a[0] = "Bonjour"


print(a.count("Hallo"))#Contar cuantas veces se repite este elemento
print(len(a))#Contar cuantos elementos tiene la tupla
print(a.index("Hola"))#Regresa la posición de un elemento