cadena1 = '53453467'
cadena2 = 'Bienvenido, maquinola'

# DIR devuelve la lista de atributos validos del objeto pasado

# upper() todo en mayuscula
mayusculas = cadena1.upper() 

# lower() todo en minusculas
minusculas = cadena1.lower() 

# capitalize() primera letra en mayuscula
primera_letra_mayuscula = cadena1.capitalize()

# find('') buscamos una cadena en otra cadena, si no hay coincidencias devuelve -1
busqueda_find = cadena1.find('s')

# index('') buscamos una cadena en otra cadena, si no hay coincidencias lanza una excepcion
busqueda_index = cadena1.index('5')
 
# isnumeric() si es numero nos devuelve true de lo contrario sera false
es_numerico = cadena1.isnumeric()
 
# si es alfanumerico true de lo contrario sera false, no puden haber caracteres especiales
es_alfanumerico = cadena2.isalpha()

# count('') contamos las coincidencias de una cadena dentro de una cadena, devuelve la cantidad de coincidencias
contar_coincidencias = cadena2.count('a')

# len('variable') contamos cuantos caracteres tiene una cadena
contar_caracteres = len(cadena1)

# startswith('') verificamos si una cadena empieza con otra cadena dada, si es asi devuelve true
empieza_con = cadena1.startswith('h')

# endwith('') verificamos si una cadena termina con otra cadena dada, si es asi devuelve true
termina_con = cadena2.endswith('la')

# replace('', '') reemplaza un pedazo de la cadena dada, por otra dada
cadena_nueva = cadena2.replace(',', ' ')

# split('', '')separar cadenas con la cadena que le pasemos
cadena_separada = cadena2.split(',')

print(cadena_separada[1])