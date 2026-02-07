# Promedio de duraciones
otros_cursos_min = 2.5
otros_cursos_maximo = 7
otros_cursos_promedio = 4
dalto_curso = 1.5

# Duracion de crudo
crudo_promedio = 5
crudo_dalto = 3.5 

# Diferenvcias de duración
diferencia_con_min = round(100 - dalto_curso/otros_cursos_min * 100,2)
diferencia_con_max = round(100 - dalto_curso / otros_cursos_maximo * 100,2)
diferencia_con_promedio = round(100 - dalto_curso/otros_cursos_promedio * 100,2)

# Calculando el porcentaje de tiempo vacio removido
tiempo_vacio_promedio = round(100 - otros_cursos_promedio / crudo_promedio,2)
tiempo_vacio_dalto = round(100 - dalto_curso / crudo_dalto,2)

# Mostrando las diferencias de duracion (Ejercicio A)
print('-------------------------')
print('El curso de dalto dura en promedio :')
print(f' - Un {diferencia_con_min}% menos que el mas rapido')
print(f' - Un {diferencia_con_max}% menos que el mas lento')
print(f' - Un {diferencia_con_promedio}% menos que el mas promedio')
print('-------------------------')

# Mostrando la cantidad de espacios vacios que se remueven (ejercicio B)
print('-------------------------')
print(f' - Un curso promedio elimina un {tiempo_vacio_promedio}% de tiempo vacio')
print(f' - Este curso elimino el {tiempo_vacio_dalto}% de tiempo vacio')
print('-------------------------')

# Mostramos difereencias si los cursos duraran 10 horas
print('-------------------------')
print(f' - Ver 10 horas de este curso equivale a ver {otros_cursos_promedio * 100 // dalto_curso / 10} horas de otros cursos')
print(f' - Ver 10 horas de otros curso equivale a ver {dalto_curso * 100 // otros_cursos_promedio / 10} horas de otros cursos')
print('-------------------------')