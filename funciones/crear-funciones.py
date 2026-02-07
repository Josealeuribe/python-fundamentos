# Creando una funcion simple
def saludar():
    print('Hols lucas, mi masestro ¿como andas?')

# Ejecutando la funcion simple
saludar()
saludar()

# Creando una funcion que tenga parametros
def saludar(nombre, sexo):
    sexo = sexo.lower()
    if (sexo == 'mujer'):
        adjetivo = 'reina'
    elif (sexo == 'hombre'):
        adjetivo = 'titan' 
    else:
        adjetivo = 'amor'
    
    print(f'Hola {nombre}, mi {adjetivo} ¿como estas?')
saludar('camila','mujer')
saludar('jose','homBRE')
saludar('romoe','no binario')

# Crear una funcion que nos retorne multiples valores
def crear_contraseña_random(num):
    chars = 'abcdefgij'
    num_entero = str(num)
    num = int(num_entero[0])
    c1 = num -2
    c2 = num
    c3 = num - 5
    contraseña = f'{chars[c1]}{chars[c2]}{chars[c3]}{num*2}'
    return contraseña, num
    
password, primer_numero = crear_contraseña_random(398)

print(f'Tu contraseña neuva es: {password}')
print(f'El numero que se utilizo para crearla fue: {primer_numero}')

