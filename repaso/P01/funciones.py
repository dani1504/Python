def mostrar_inventario(servidores):
    """Muestra la información básica de los servidores recibidos."""
    if not servidores:
        print("Lista vacía")
        return
    print(f"{'ID':<10}{'NOMBRE':<15}{'ROL':<15}{'ESTADO':<15}{'CPU':<10}{'RAM':<10}")
    print("-"*80)
    for x in servidores:
        cpu = f"{x['cpu']}%"
        ram = f"{x['ram']}%"
        print(f"{x['id']:<10}{x['nombre']:<15}{x['rol']:<15}{x['estado']:<15}{cpu:<10}{ram:<10}")

#APARTADO 2. BÚSQUEDA.
def buscar_por_id(servidores, identificador):
    """Devuelve el diccionario correspondiente o None si no existe."""
    if not servidores:
        print("El servidor esta vacío")
        return
    for x in servidores:
        if x['id'] == identificador:
            return x
    return None

# APARTADO 3
def filtrar_por_estado(servidores, estado):
    """Devuelve una lista con los servidores del estado indicado."""
    return [ x for x in servidores if x['estado'].lower() == estado.strip().lower() ]


def filtrar_por_rol(servidores, rol):
    """Devuelve una lista con los servidores del rol indicado."""
    return [ x for x in servidores if x['rol'].lower() == rol.strip().lower() ]

# APARTADO 4
def calcular_resumen(servidores):
    """Devuelve un diccionario con las estadísticas globales."""
    total = len(servidores)
    lencendidos = filtrar_por_estado(servidores, "encendido")
    encendidos = len(lencendidos)
    apagados = total - encendidos

    if total != 0:
        disponibilidad = ( encendidos / total )* 100
    else:
        disponibilidad = 0.0

    diccionario = {
        "total": total,
        "encendidos": encendidos,
        "apagados": apagados,
        "disponibilidad": disponibilidad
    }
    return diccionario

    
def mostrar_resumen(servidores):
    """Presenta las estadísticas de forma legible.""" 
    diccionario = calcular_resumen(servidores)
    print(f"Total: {diccionario['total']}")
    print(f"Encendidos: {diccionario['encendidos']}")
    print(f"Apagados: {diccionario['apagados']}")
    print(f"Disponibilidad: {diccionario['disponibilidad']:.2f}%")

# APARTADO 5. AMPLIA ESTADÍSTICAS
def calcular_resumen(servidores):
    """Devuelve un diccionario con las estadísticas globales."""
    total = len(servidores)
    lencendidos = filtrar_por_estado(servidores, "encendido")
    encendidos = len(lencendidos)
    apagados = total - encendidos
    suma_cpu = 0
    for x in servidores:
        if x['estado'] == "encendido":
            suma_cpu += x['cpu']
    cpu_media = suma_cpu / encendidos

    suma_ram = 0
    for x in servidores:
        if x['estado'] == "encendido":
            suma_ram += x['ram']
    ram_media = suma_ram / encendidos
    
    if total != 0:
        disponibilidad = ( encendidos / total )* 100
    else:
        disponibilidad = 0.0

    diccionario = {
        "total": total,
        "encendidos": encendidos,
        "apagados": apagados,
        "disponibilidad": disponibilidad,
        "cpu_media": cpu_media,
        "ram_media": ram_media
    }
    return diccionario

def mostrar_resumen(servidores):
    """Presenta las estadísticas de forma legible."""
    diccionario = calcular_resumen(servidores)
    print(f"Total: {diccionario['total']}")
    print(f"Encendidos: {diccionario['encendidos']}")
    print(f"Apagados: {diccionario['apagados']}")
    print(f"Disponibilidad: {diccionario['disponibilidad']:.2f}%")
    print(f"CPU_media: {diccionario['cpu_media']:.2f}%")
    print(f"RAM_media: {diccionario['ram_media']:.2f}%")

#APARTADO 6. DICCIONARIOS ANIDADOS
def mostrar_servicios(servidor):
    """Muestra los servicios y su estado en un servidor."""
    


def mostrar_servicios_empresa(servidores):
    """Muestra los servicios y su estado de todos los servidores."""



def contar_servicios_inactivos(servidores):
    """Cuenta servicios inactivos en servidores encendidos.
       y lo devuelve comoo resultado"""

    