# Creando una funcion que muestre la serie fibonacci entre 0 y el numero dado

def fibonacci(num):
    a,b = 0,1
    fibonacci_lista = [0]
    for i in range(num):
        if b > num: return fibonacci_lista
        else:
            fibonacci_lista.append(b)
            a,b = b,a+b
            
resultado = fibonacci(34)
print(resultado)

# El mismo codigo que el de arriba pero simplificado en una sola linea
# Investigar las funciones

primos_hasta = lambda num: list(filter(lambda x: all(x % i != 0 for i in range(2, int(x ** 0.5)+1)),range(2, num)))

