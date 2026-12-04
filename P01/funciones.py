# Aqui se encuentran todas las funciones de esta practica
# A01

def mostrar_inventario(servidores):
    """Muestra la información básica de los servidores recibidos."""
    if servidores:
        print("-"*70)
        print(f"{'ID':<5}{'NOMBRE':<12}{'ROL':<16}{'ESTADO':<12}{'CPU':<5}{'RAM'}")
        print("-"*70)
        for servidor in servidores:
            cpu_texto = f"{servidor["cpu"]}%"
            ram_texto = f"{servidor["ram"]}%"
            print(f"{servidor['id']:<5}{servidor['nombre']:<12}{servidor['rol']:<16}{servidor['estado']:<12}{cpu_texto:<5}{ram_texto}")
    else:
        print("La lista esta  vacia")
    

#A02

def buscar_por_id(servidores, identificador):
    """Devuelve el diccionario correspondiente o None si no existe."""
    
    for x in servidores:
        if x["id"] == identificador:
            return x
    return None

# A03

def filtrar_por_estado(servidores, estado):
    """Devuelve una lista con los servidores del estado indicado."""
    return[ x for x in servidores if x["estado"] == estado]
    

def filtrar_por_rol(servidores, rol):
    """Devuelve una lista con los servidores del rol indicado."""
    return[x for x in servidores if x["rol"] == rol]

#A04

def calcular_resumen(servidores):
    """Devuelve un diccionario con las estadísticas globales."""
    total = len(servidores)
    encendidos = len(filtrar_por_estado(servidores, "encendido"))
    apagados = total - encendidos
    if total ==0:
        disponibilidad = 0.0
    else:
        disponibilidad = (encendidos / total) * 100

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

    print(f"Total: {diccionario["total"]}")
    print(f"Encendidos: {diccionario["encendidos"]}")
    print(f"Apagados: {diccionario["apagados"]}")
    print(f"Disponibilidad: {diccionario["disponibilidad"]}0%")

#A05

def calcular_resumen(servidores):
    """Devuelve un diccionario con las estadísticas globales."""
    total = len(servidores)
    encendidos = len(filtrar_por_estado(servidores, "encendido"))
    apagados = total - encendidos
    if total ==0:
        disponibilidad = 0.0
    else:
        disponibilidad = (encendidos / total) * 100
    
    servidor_encendido = filtrar_por_estado(servidores, "encendido")

    suma_cpu= 0
    for x in servidor_encendido:
        suma_cpu += x["cpu"]
    
    cpu_media = suma_cpu / encendidos

    suma_ram=0
    for x in servidor_encendido:
        suma_ram += x["ram"]

    ram_media = suma_ram / encendidos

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

    print(f"Total: {diccionario["total"]}")
    print(f"Encendidos: {diccionario["encendidos"]}")
    print(f"Apagados: {diccionario["apagados"]}")
    print(f"Disponibilidad: {diccionario["disponibilidad"]}0%")
    print(f"CPU media (encendidos): {diccionario["cpu_media"]:.2f}%")
    print(f"RAM media (encendidos): {diccionario["ram_media"]:.2f}%")

#A06

def mostrar_servicios(servidor):
    """Muestra los servicios y su estado en un servidor."""
    for x in servidor:
        x["servicios"]
    return servidor

def mostrar_servicios_empresa(servidores):
    """Muestra los servicios y su estado de todos los servidores."""


def contar_servicios_inactivos(servidores):
    """Cuenta servicios inactivos en servidores encendidos.
    y lo devuelve comoo resultado"""
    