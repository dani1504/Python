import funciones as f
from productos import LISTA_dummy
productos = LISTA_dummy
# print(productos)

# f.mostrar_productos(productos)

# titulo = f.buscar_por_titulo(productos, "powder        ")
# f.mostrar_productos(titulo)

# filtro = f.filtrar_productos(productos, "fragrances", 49.99, 13)
# f.mostrar_productos(filtro)

# ejercicio3 = f.filtrar_productos (productos, None, None, True)
# f.mostrar_productos(ejercicio3)

# diccionario = f.calcular_estadisticas(productos)
# print(diccionario)

# res = f.analizar_reviews(productos[0])
# print(res)

res = f.generar_alertas(productos, 200)
print(res)