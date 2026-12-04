from servidores import SERVIDORES, LISTAUNO
import funciones as f
# APARTADO 1. MOSTRAR INVENTARIO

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

#APARTADO 6
#f.mostrar_servicios(SERVIDORES[0])
#res = f.contar_servicios_inactivos(SERVIDORES)
#print(res)

#APARTADO 7
#estado = f.cambiar_estado(SERVIDORES, 101, "apagado")
#print(estado)

try:
    f.cambiar_servicio(SERVIDORES, 101, "ssh", "inactivo")
    f.mostrar_servicios_empresa(SERVIDORES)
except ValueError as e:
    print(f"Error: {e}")
