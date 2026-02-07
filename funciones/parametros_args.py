# Forma no optima de sumar valores
def suma(lista):
    numeros_sumados = 0
    for numero in lista :
        numeros_sumados = numeros_sumados + numero
    return numeros_sumados
resultado = suma([5,3,9,10,20,3])
print(resultado)

# Froma optima de sumar valores
def suma_total(numeros):
    return sum([5,3,9,10,20,3])
resultado = suma_total([5,3,9,10,20,3])
print(resultado)

# Lo mismo que arriba pero utilizando el operador * como argumento (*args)
def suma(nombre,*numeros):
    return f'{nombre}, La suma de tus valores es: {sum(numeros)}'
resultado = suma ('Lucas',5,3,9,10,29,3)

