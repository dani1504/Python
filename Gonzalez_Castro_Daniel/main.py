import funciones as f
from datos import TAREAS, ALMACENES
#APARTADO1
f.main(TAREAS, ALMACENES) # PARA COMPROBAR QUE LA EXCEPCIÓN LA TRATAMOS BIEN
f.main([]) # PARA COMPROBAR QUE LA EXCEPCIÓN LA TRATAMOS BIEN

# APARTAD0 2
# f.mostrar_tareas(TAREAS)

#APARTADO3
# res = f.buscar_tarea(TAREAS, "BK02")
# f.mostrar_tareas([res])

#APARTADO 4
# filtro = f.filtar_por_estado([], "fallida")
# f.mostrar_tareas(filtro)

#APARTADO 5
# f.mostrar_almacenes(ALMACENES)

#APARTADO 6
# alertas = f.generar_alertas(TAREAS, ALMACENES, umbral=60)
# print(alertas)

# f.mostrar_alertas(TAREAS, ALMACENES)