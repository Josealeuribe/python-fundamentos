# Creando diccionarios con dict()
diccionario = dict(nombre='lucas', apellidos='dalto')

# Las listas no pueden ser claves y usamos fronzent para meter conjuntos
diccionario = {frozenset(['Dalto', 'Rancio']):'jajaja'}

# Creando diccionarios con fromkeys() valor por defecto: none
diccionario = dict.fromkeys(['nombre','apellido'],'No se')

print(diccionario)