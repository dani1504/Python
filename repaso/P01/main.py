from servidores import SERVIDORES, LISTAUNO
import funciones as f
# APARTADO 1. MOSTRAR INVENTARIO
# f.mostrar_inventario(SERVIDORES)

# APARTAD 2. BUSCAR POR ID
# res = f.buscar_por_id(SERVIDORES, 101)
# Como dice que reutilicemos la funcion de arriba hacemos:
# f.mostrar_inventario([res])

# APARTADO 3. FILTRADO
#res = f.filtrar_por_estado(SERVIDORES, "encendido")
#f.mostrar_inventario(res)
#resultado = f.filtrar_por_rol(SERVIDORES, "web")
#f.mostrar_inventario(resultado)

# APARTADO 4. ESTADÍSTICAS
#res = f.calcular_resumen(SERVIDORES)
#print(res)
#f.mostrar_resumen(SERVIDORES)

#APARTADO 6
f.mostrar_servicios(SERVIDORES[0])
