#DICCIONARIOS
#Crear y mostrar un diccionario
a={}
print(a)
#clave:valor
a={
    "Nombre":"Einstein",
    "Edad": 70,
    "Domicilio":"Av. La palma",
    "Telefono":"4141234390"
}
print(a)

#Modificar un valor del diccionario
a["Edad"]=60
print(a)
print(a["Nombre"])

#Borrar un elemento del diccionario
del a["Edad"]
print(a)
a.pop("Nombre")
a.popitem()
print(a)

#Agregar un elemento al diccionario
a["Titulo"]="Ing. en Física"
print(a)

a={
    "Nombre":"Einstein",
    "Edad": 70,
    "Domicilio":"Av. La palma",
    "Telefono":"4141234390"
}

# print(a.keys())
# print(a.values())
# print(a.items())

for clave in a.keys():
    print(clave)

for valor in a.values():
    print(valor)

for clave, valor in a.items():
    print(clave , " : " , valor)


b=[{
    "Nombre":"Einstein",
    "Edad": 70,
    "Domicilio":"Av. La palma",
    "Telefono":["4141234393", "4141234391","4141234392"]
},
{
    "Nombre":"Newton",
    "Edad": 50,
    "Domicilio":"Av. La palma",
    "Telefono":"4141235390"
},{
    "Nombre":"Pascal",
    "Edad": 60,
    "Domicilio":"Av. La palma",
    "Telefono":"4141234391"
},
]

print(b)

#Agregar un diccionario más a la lista
b.insert(1,{
    "Nombre":"Eliel",
    "Edad": 20,
    "Domicilio":"Tequisquiapan",
    "Telefono":"4141234390"
})

#Agregar un elemento a Newton
b[2]["Apellido"]="Issac"

#Borrar el ultimo elemento del arreglo
b.pop()

#Modificar la edad de Einstein
b[0]["Edad"]=57
print(b)

#Mostrar el segundo teléfono de Einstein
print(b[0]["Telefono"][1])
