diccionario = {
    'nombre' : 'Lucas',
    'apellido' : 'Dalto',
    'subs' : 1000000    
}

# keys() Devuelve las claves (tambien nos sirve para iterar)
claves = diccionario.keys()

# get() Obteniendo un elemento co get (si no encuentra nada el programa continua)
valor_De_kasdks = diccionario.get('kasdks')
print('hola papa, el programa continua')

# pop() Eliminadn un elemtno del diccionario
diccionario.pop('subs')

# items() Obteniendo un elemento dict_items iterable
diccionario_iterable = diccionario.items()

# clear() Eliminando todo del diccionario
diccionario.clear()

print(claves) 