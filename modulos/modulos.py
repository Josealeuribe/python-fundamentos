# Importando un modulo y asignandole el nombre 'm_saludar
# import modulo_saludar as m_saludar

# Desde ese modulo, importamos dos funciones y cambiamos el nombre
from modulo_saludar import saludar as saludar_normal, saludar_raro as saludar_como_coscu

# Creamos las variables con los saludos
saludo = saludar_normal('Lucas')
saludar_raro = saludar_como_coscu('fran')

# Mostramos los resultados
print(saludo)
print(saludar_raro)

# Para ver las propiedades de los metodos de el namespace
# print(dir(m_saludar))

# accedemos al nombre del modulo
print(__name__)

# Accedemos al nombre del modulo llamado
# print