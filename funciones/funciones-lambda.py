numeros = [1,2,3,4,5,6,7,8,9,11,13,14,15,20]

# Creando una funcion lambda para multiplicar por dos
multiplicando_por_dos = lambda x : x*2

# Creando funcion comun que diga si es par o no
def es_par(num):
    if (num%2==0):
        return True
    
# Usando filter con una funcion comun
numeros_pares = filter(es_par,numeros)
print(numeros_pares)

# Creando lo mismo que antes pero con la funcion lambda
numeros_pares1 = filter(lambda numeros:numeros%2 == 0,numeros)
print(list(numeros_pares1))

