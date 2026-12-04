def mostrar_menu():
    print("=== CONSOLA DE INVENTARIO LINUX ===")
    print("1. Ver inventario \n2. Buscar servidor por ID \n3. Filtrar por rol\n4. Resumen de la infraestructura\n5. Ver servicios de un servidor\n6. Cambiar estado de un servidor\n7. Cambiar estado de un servicio\n0. Salir")

def menu(servidores):
    while True:
        mostrar_menu()
        opcion = int(input("Elige una opcion: "))
        match opcion:
            case 1:
                print("Has elegido la opcion 1")
                mostrar_inventario(servidores)
            case 2:
                print("Has elegido la opcion 2")
                id = int(input("Ingresa el id del servidor: "))
                servidor = buscar_por_id(servidores, id)
                if servidor != None:
                    mostrar_inventario([servidor])
                else:
                    print("No se encontro ningun servidor con ese ID")
            case 3:
                print("Has elegido la opcion 3")
                rol = input("Ingrese el rol del servidor: ")
                servidor = filtrar_por_rol(servidores, rol)
                if rol:
                    mostrar_inventario(servidor)
                else:
                    print("No se encontro ningun servidor con ese rol")
            case 4:
                print("Has elegido la opcion 4")
                mostrar_resumen(servidores)
            case 5:
                print("Has elegido la opcion 5")
                numero = int(input("Ingresa el numero del servidor: "))
                mostrar_servicios(servidores[numero])
            case 6:
                print("Has elegido la opcion 6")
            case 7:
                print("Has elegido la opcion 7")
            case 8:
                print("Has elegido la opcion 8")
            case 0:
                return
            case _:
                print("No ha indicado ninguna opcion contemplada")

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
    if not servidor:
        print("Datos del servidor no validos")
        return #Para comprobar que el servidor tiene datos dentro
    
    servicios = servidor.get('servicios', {})
    if not servicios:
        print("No hay servicios disponibles")
        return
    
    for servicio, estado in servicios.items():
        print(f"Servicio: {servicio:<10}  Estado: {estado:<5}")



def mostrar_servicios_empresa(servidores):
    """Muestra los servicios y su estado de todos los servidores."""
    if not servidores:
        print("La lista esta vacia")
        return
    
    for x in servidores:
        mostrar_servicios(x)
        print("-"*40)


def contar_servicios_inactivos(servidores):
    """Cuenta servicios inactivos en servidores encendidos.
       y lo devuelve comoo resultado"""
    inactivos = 0
    for x in servidores:
        if x['estado'] == "encendido":
            for estado in x["servicios"].values():
                if estado == "inactivo":
                    inactivos += 1
    return inactivos

# APARTADO 7
def cambiar_estado(servidores, identificador, nuevo_estado):
    """Simula un cambio entre 'encendido' y 'apagado'."""
    if not servidores:
        print("servidor no valido")
        return

    if nuevo_estado not in ("encendido", "apagado"):
        raise ValueError(f"Estado {nuevo_estado} no permitido")

    for x in servidores:
        if x['id'] == identificador:
            x['estado'] = nuevo_estado
            return x

    raise ValueError("No existe un servidor con ese ID.")

def cambiar_servicio(servidores, identificador, nombre_servicio, nuevo_estado):
    """Simula un cambio entre 'activo' e 'inactivo'."""

    if nuevo_estado not in ("inactivo", "activo"):
        raise ValueError("Estado no permitido")

    for x in servidores:
        if x['id'] == identificador:
            if x['estado'] != "encendido":
                raise ValueError("Tiene que estar el servidor encendido")
            if nombre_servicio not in x['servicios']:
                raise ValueError("Estado no permitido")
            x["servicios"][nombre_servicio] = nuevo_estado
            return

    if identificador not in servidores:
        raise ValueError("No existe un servidor con ese ID")
                 
            
