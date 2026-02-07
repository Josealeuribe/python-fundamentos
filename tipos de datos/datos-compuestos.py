# creando una lista (se puede modificar)
lista = ['Lucas Dalto', 'soy dalto', True, 1.85]

# creando una tupla (no se puede modificar)
tupla = ('Lucas Dalto', 'soy dalto', True, 1.85)

# esto es valido
lista[3] = 'maquinola'

# esto no
# tupla[3] = 'maquinola'

# creando un conjunto (set) (no se accede a elementos indice, no almacena datos duplicados)
conjunto = ('Lucas Dalto', 'soy dalto', True, 1.85)

# print(conjunto[3]) -> no puede acceder a el elemento

# creando un diccionario (dict) (la estructura es key : value y separamos con coma)
diccionario = {
    'nombre' : 'Lucas Dalto',
    'canal' : 'soy dalto',
    'esta_emocionado' : True,
    'altura' : 1.85,
    'dato_duplicado' : 'soy dalto'
}

print(diccionario['altura'] + 2)
print(lista[3])