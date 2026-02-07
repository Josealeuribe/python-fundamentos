# Creando una funcion de 3 parametros
def frase(nombre,apellido,adejtivo):
    return f'hola {nombre} {apellido}, sos muy {adejtivo}'

# Utilizanod keyword arguments
frase_resultante = frase(adejtivo = 'capo', nombre = 'lucas',apellido = 'dalto')
print(frase_resultante)

# Creando una funcion con parametro opcional y un valor por defecto
def frase(nombre,apellido,adejtivo = 'tonto'):
    return f'hola {nombre} {apellido}, sos muy {adejtivo}'

frase_resultante = frase('lucas','dalto','inteligente')
print(frase_resultante)
