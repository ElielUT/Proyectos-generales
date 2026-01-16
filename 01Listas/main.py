print("Hola Mundo con Python")

#LISTAS
#Declaración de la lista e imprimir
a=[]
print(a)
a=["Hola", "Buenos días", "Saludos"]
print(a)
print(a[1])

#Modificar Listas
a[0]="Hello"
print(a)
a.append("Boungirno")
print(a)
a.insert(1,"Hola")

#Borrar un elemento
#a.pop()#Elimina el ultimo elemento de la lista
#print(a)
#a.remove("Buenos días")
#print(a)
#a.clear()
#print(a)

#Funciones
print(a.count("Boungirno"))
#contar elementos de la lista
print(len(a))
#contar en que posición esta un elemento
print(a.index("Buenos días"))
#Ordenar datos numéricos
a=[0,4,6,10]
a.sort()
print(a)