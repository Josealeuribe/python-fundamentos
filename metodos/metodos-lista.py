# list() Creando una losta con 
lista = list(['hola', 'dalto', 34, 56, 23])

# len() Devuelve la cantidad de elementos a a lista
cantidad_elementos = len(lista)

# append('') Agregando un elemento de la lista
lista.append('JAJAJAJA')

# insert(¨¨,¨¨) Agregando un elemento a la lista en un indice especifico
lista.insert(2,'TOMA MAMA')

# extend([]) Agregando varios elementos a la lista
lista.extend([False, 2030])

# pop(#) Eliminado un elemento (por su indice)
lista.pop(0) # -1 para eliminar el ultimo, -2 para eliminar el anteultimo, y asi sucesivamente

# remove('') Removiendo un elemento de la lista por su valor 
lista.remove('TOMA MAMA')

# sort(#) Ordenamos la lista de forma ascendente (si usamos el parametro reverse=True lo ordena en reversa)
lista.sort(reverse=True)
 
# reverse() Invirtiendo los elementos de una lista
lista.reverse()
 
print(lista)

