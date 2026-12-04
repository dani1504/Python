"""
SIMULACRO DE EXAMEN - PROGRAMACIÓN EN PYTHON (Nivel P01 + Alertas/Fichas P02)
=============================================================================
Instrucciones generales:
- Implementa el cuerpo de cada función sustituyendo `pass` por tu código.
- No modifiques la estructura de los datos globales `SERVIDORES` ni las firmas
  (nombres y parámetros) de las funciones.
- No accedas a la variable global `SERVIDORES` desde dentro de las funciones;
  usa siempre el parámetro `servidores` (o `servidor`).
- Controla las excepciones en el menú (`main`) usando `try / except ValueError`
  para que el programa nunca se cierre bruscamente por una entrada errónea.
"""

SERVIDORES = [
    {
        "id": 101,
        "nombre": "web-01",
        "ip": "192.0.2.10",
        "rol": "web",
        "estado": "encendido",
        "cpu": 42,
        "ram": 55,
        "servicios": {"ssh": "activo", "nginx": "activo"},
    },
    {
        "id": 102,
        "nombre": "web-02",
        "ip": "192.0.2.11",
        "rol": "web",
        "estado": "encendido",
        "cpu": 91,
        "ram": 82,
        "servicios": {"ssh": "activo", "nginx": "activo"},
    },
    {
        "id": 103,
        "nombre": "db-01",
        "ip": "192.0.2.20",
        "rol": "bd",
        "estado": "encendido",
        "cpu": 76,
        "ram": 94,
        "servicios": {"ssh": "activo", "mariadb": "activo"},
    },
    {
        "id": 104,
        "nombre": "db-02",
        "ip": "192.0.2.21",
        "rol": "bd",
        "estado": "apagado",
        "cpu": 22,
        "ram": 63,
        "servicios": {"ssh": "activo", "mariadb": "inactivo"},
    },
    {
        "id": 105,
        "nombre": "dns-01",
        "ip": "192.0.2.30",
        "rol": "dns",
        "estado": "encendido",
        "cpu": 18,
        "ram": 27,
        "servicios": {"ssh": "activo", "bind9": "activo"},
    },
    {
        "id": 106,
        "nombre": "backup-01",
        "ip": "192.0.2.40",
        "rol": "copias",
        "estado": "encendido",
        "cpu": 88,
        "ram": 92,
        "servicios": {"ssh": "activo", "rsync": "inactivo"},
    },
    {
        "id": 107,
        "nombre": "proxy-01",
        "ip": "192.0.2.50",
        "rol": "proxy",
        "estado": "apagado",
        "cpu": 39,
        "ram": 44,
        "servicios": {"ssh": "activo", "squid": "activo"},
    },
    {
        "id": 108,
        "nombre": "monitor-01",
        "ip": "192.0.2.60",
        "rol": "monitorizacion",
        "estado": "encendido",
        "cpu": 67,
        "ram": 72,
        "servicios": {"ssh": "inactivo", "prometheus": "activo"},
    },
]


# ==============================================================================
# EJERCICIO 1 (1,25 puntos) - Listado formateado
# ==============================================================================
def mostrar_inventario(servidores):
    """Muestra en una tabla alineada: ID, NOMBRE, IP, ROL, ESTADO, CPU% y RAM%.

    Requisitos:
    - Si `servidores` está vacía, imprime "No hay servidores en el inventario."
      y termina.
    - Usa f-strings para alinear columnas.
    """


# ==============================================================================
# EJERCICIO 2 (1,50 puntos) - Búsqueda y filtrado combinable
# ==============================================================================
def buscar_por_id(servidores, identificador):
    """Devuelve el diccionario del servidor con ese ID o None si no existe."""



def filtrar_servidores(servidores, estado=None, rol=None, cpu_min=None):
    """Devuelve una NUEVA lista con los servidores que cumplan los filtros activos.

    Requisitos:
    - No modifiques la lista original `servidores`.
    - `estado`: coincidencia exacta sin distinguir mayúsculas/minúsculas.
    - `rol`: coincidencia exacta sin distinguir mayúsculas/minúsculas.
    - `cpu_min`: servidores con cpu >= cpu_min.
    - Si un parámetro es None, ese filtro no se aplica.
    - Todos los filtros activos se combinan con lógica Y (and).
    """
    lista = []
    for servidor in servidores:
      if (
        (estado is None or servidor["estado"].lower() == estado.strip().lower())
        and (rol is None or servidor["rol"].lower() == rol.strip().lower())
        and (cpu_min is None or servidor["cpu"] >= cpu_min)
        ):
          lista.append(servidor)
    return lista
    



# ==============================================================================
# EJERCICIO 3 (1,75 puntos) - Estadísticas y agrupación por clave
# ==============================================================================
def calcular_estadisticas(servidores):
    """Devuelve un diccionario con las estadísticas globales del parque:
    - 'total': int -> número total de servidores.
    - 'encendidos': int -> cantidad de servidores en estado 'encendido'.
    - 'apagados': int -> cantidad de servidores en estado 'apagado'.
    - 'cpu_media_encendidos': float -> media de CPU SOLO de los servidores
      encendidos, redondeada a 2 decimales (0.0 si no hay encendidos).
    - 'mas_cargado': dict | None -> diccionario del servidor encendido con mayor
      RAM (o None si no hay ningún servidor encendido).
    - 'por_rol': dict -> diccionario {rol: cantidad_de_servidores}.

    Nota: Debe funcionar también si `servidores` es una lista vacía [].
    """
    if not servidores:
      return {
        "total": 0,
        "encendidos": 0,
        "apagados": 0,
        "mas_cargado": None,
        "suma_cpu": 0,
        "por_rol": { }
      }

    total = len(servidores)
    encendidos = 0
    mas_cargado = None
    suma_cpu = 0
    por_rol = { }

    if total != 0:
      mas_cargado = servidores[0]
      for x in servidores:
        if x['estado'] == "encendido":
          if mas_cargado is None or mas_cargado["ram"] < x["ram"]:
            mas_cargado = x
          encendidos += 1
          suma_cpu += x['cpu']
        rol = x["rol"]
        por_rol[rol] = por_rol.get(rol, 0) +1

    apagados = total - encendidos
    if encendidos > 0:
      cpu_media = round(suma_cpu / encendidos, 2)
    else: 
      cpu_media = 0.0

    diccionario = {
      "total": total,
      "encendidos": encendidos,
      "apagados": apagados,
      "mas_cargado": mas_cargado,
      "suma_cpu": cpu_media,
      "por_rol": por_rol
    }    
    return diccionario

res = calcular_estadisticas(SERVIDORES)
print(res)

# ==============================================================================
# EJERCICIO 4 (1,50 puntos) - Diccionarios anidados
# ==============================================================================
def contar_servicios_inactivos(servidores):
    """Cuenta cuántos servicios están 'inactivo' en servidores 'encendido'."""
    inactivos = 0
    for x in servidores:
      if x['estado'] == "encendido":
        for servicio in x['servicios'].values():
          if servicio == "inactivo":
            inactivos += 1
    return inactivos

print(contar_servicios_inactivos(SERVIDORES))


def listar_servidores_con_servicio(servidores, nombre_servicio, solo_activos=False):
    """Devuelve una lista con los NOMBRES (str) de los servidores que tienen
    instalado `nombre_servicio` (sin distinguir mayúsculas/minúsculas).

    - Si `solo_activos` es True, además el servicio debe estar en estado 'activo'.
    - Nota: No importa si el servidor está encendido o apagado, solo si tiene
      el servicio registrado (y activo si se solicita).
    """
    lista = []
    buscado = nombre_servicio.strip().lower()

    for x in servidores:
        servicios = x.get("servicios", {})
        for servicio, estado in servicios.items():
            if servicio.lower() == buscado:
                if not solo_activos or estado == "activo":
                    lista.append(x["nombre"])
    return lista
  
res = listar_servidores_con_servicio(SERVIDORES, "nginx", solo_activos=False)
print(res)

# ==============================================================================
# EJERCICIO 5 (1,50 puntos) - Detección de incidencias (Estilo P02 sobre P01)
# ==============================================================================
def generar_alertas(servidores, umbral_cpu=85, umbral_ram=90):
    """Recorre los servidores ENCENDIDOS y devuelve una lista de diccionarios
    de alerta con las claves: 'id', 'nombre', 'tipo' y 'mensaje'.

    Reglas (solo se evalúan en servidores cuyo estado == 'encendido'):
    1. Si cpu >= umbral_cpu -> tipo 'CPU_ALTA'
    2. Si ram >= umbral_ram -> tipo 'RAM_ALTA'
    3. Si el servidor tiene algún servicio con estado 'inactivo' ->
       tipo 'SERVICIO_CAIDO' (un diccionario de alerta por cada servicio caído,
       indicando el nombre del servicio en 'mensaje').

    Nota: Un mismo servidor encendido puede generar varias alertas distintas.
    Los servidores apagados NO generan alertas.
    """
    alertas = []

    for x in servidores:
      if x["estado"] == "encendido":
        if x["cpu"] >= umbral_cpu:
          alertas.append({
            "id": x["id"],
            "nombre": x["nombre"],
            "tipo": "CPU_ALTA",
            "mensaje": f"Uso de CPU elevado ({x['cpu']}% >= {umbral_cpu}%)",
          })

          if x["ram"] >= umbral_ram:
            alertas.append({
              "id": x["id"],
              "nombre": x["nombre"],
              "tipo": "RAM_ALTA",
              "mensaje": f"Uso de RAM elevado ({x['ram']}% >= {umbral_ram}%)",
            })

          for servicio, estado in x.get("servicios", {}).items():
            if estado == "inactivo":
              alertas.append({
                "id": x["id"],
                "nombre": x["nombre"],
                "tipo": "SERVICIO_CAIDO",
                "mensaje": f"El servicio '{servicio}' está inactivo",
              })
    return alertas


# ==============================================================================
# EJERCICIO 6 (1,50 puntos) - Modificación de estados y excepciones
# ==============================================================================
def cambiar_estado_servidor(servidores, identificador, nuevo_estado):
    """Cambia el estado de un servidor entre 'encendido' y 'apagado'.

    Excepciones:
    - Si `nuevo_estado` no es 'encendido' ni 'apagado':
      raise ValueError("Estado de servidor no válido.")
    - Si `identificador` no existe:
      raise ValueError("No existe un servidor con ese ID.")
    """
  
    if nuevo_estado not in ("encendido", "apagado"):
        raise ValueError("Estado de servidor no válido.")

    for x in servidores:
        if x["id"] == identificador:
            x["estado"] = nuevo_estado
            return

    raise ValueError("No existe un servidor con ese ID.")


def cambiar_estado_servicio(servidores, identificador, nombre_servicio, nuevo_estado):
    """Cambia el estado de un servicio entre 'activo' e 'inactivo'.

    Excepciones:
    - Si `nuevo_estado` no es 'activo' ni 'inactivo':
      raise ValueError("Estado de servicio no válido.")
    - Si `identificador` no existe:
      raise ValueError("No existe un servidor con ese ID.")
    - Si el servidor está 'apagado':
      raise ValueError("No se puede modificar un servicio con el servidor apagado.")
    - Si `nombre_servicio` no está registrado en ese servidor:
      raise ValueError("El servicio no está instalado en este equipo.")
    """
    


# ==============================================================================
# EJERCICIO 7 (1,00 punto) - Menú interactivo con control de excepciones
# ==============================================================================
def menu():
    """Menú principal en bucle hasta que el usuario elija 0.

    Opciones:
    1. Mostrar inventario completo
    2. Buscar servidor por ID
    3. Filtrar servidores (por estado, rol y CPU mínima; Enter para omitir)
    4. Mostrar estadísticas globales
    5. Consultar servidores por servicio instalado
    6. Mostrar alertas de sistemas
    7. Cambiar estado de un servidor
    8. Cambiar estado de un servicio
    0. Salir

    Requisitos:
    - Usa `try / except ValueError` para capturar tanto errores de conversión
      numérica (`int()`, `float()`) como los `ValueError` lanzados por tus
      funciones sin que el programa se cierre.
    """

    """Menú principal en bucle usando match/case hasta que el usuario elija 0."""
    while True:
        print("\n=========== GESTIÓN DE SERVIDORES ===========")
        print("1. Mostrar inventario completo")
        print("2. Buscar servidor por ID")
        print("3. Filtrar servidores")
        print("4. Mostrar estadísticas globales")
        print("5. Consultar servidores por servicio instalado")
        print("6. Mostrar alertas de sistemas")
        print("7. Cambiar estado de un servidor")
        print("8. Cambiar estado de un servicio")
        print("0. Salir")

        opcion = input("Selecciona una opción: ").strip()

        match opcion:
            case "0":
                print("Saliendo del programa...")
                break

            case "1":
                mostrar_inventario(SERVIDORES)

            case "2":
                try:
                    id_buscado = int(input("Introduce el ID del servidor: "))
                    srv = buscar_por_id(SERVIDORES, id_buscado)
                    if srv is not None:
                        mostrar_inventario([srv])
                    else:
                        print("No existe ningún servidor con ese ID.")
                except ValueError:
                    print("Error: el ID debe ser un número entero.")

            case "3":
                estado = input("Estado (encendido/apagado, Enter para omitir): ").strip()
                if not estado:
                    estado = None

                rol = input("Rol (Enter para omitir): ").strip()
                if not rol:
                    rol = None

                cpu_txt = input("CPU mínima (Enter para omitir): ").strip()
                try:
                    cpu_min = int(cpu_txt) if cpu_txt else None
                    filtrados = filtrar_servidores(SERVIDORES, estado, rol, cpu_min)
                    mostrar_inventario(filtrados)
                except ValueError:
                    print("Error: la CPU mínima debe ser un número entero.")

            case "4":
                stats = calcular_estadisticas(SERVIDORES)
                print("\n--- ESTADÍSTICAS GLOBALES ---")
                print(f"Total servidores: {stats['total']}")
                print(f"Encendidos: {stats['encendidos']} | Apagados: {stats['apagados']}")
                print(f"CPU media (encendidos): {stats['cpu_media_encendidos']}%")
                if stats["mas_cargado"] is not None:
                    print(
                        f"Más cargado (RAM): {stats['mas_cargado']['nombre']} "
                        f"({stats['mas_cargado']['ram']}%)"
                    )
                else:
                    print("Más cargado (RAM): Ninguno")
                print("Servidores por rol:")
                for rol, cant in stats["por_rol"].items():
                    print(f"  - {rol}: {cant}")

            case "5":
                serv = input("Nombre del servicio: ").strip()
                solo_act = input("¿Solo donde esté activo? (s/n): ").strip().lower()
                solo_activos = solo_act == "s"
                nombres = listar_servidores_con_servicio(SERVIDORES, serv, solo_activos)
                if not nombres:
                    print("No se encontraron servidores con ese criterio.")
                else:
                    print("Servidores encontrados:", ", ".join(nombres))

            case "6":
                alertas = generar_alertas(SERVIDORES)
                if not alertas:
                    print("No hay alertas activas.")
                else:
                    for alerta in alertas:
                        print(
                            f"[{alerta['tipo']}] {alerta['nombre']} "
                            f"(ID {alerta['id']}): {alerta['mensaje']}"
                        )

            case "7":
                try:
                    id_srv = int(input("ID del servidor: "))
                    nuevo_estado = input("Nuevo estado (encendido/apagado): ").strip().lower()
                    cambiar_estado_servidor(SERVIDORES, id_srv, nuevo_estado)
                    print("Estado del servidor actualizado correctamente.")
                except ValueError as e:
                    print(f"Error: {e}")

            case "8":
                try:
                    id_srv = int(input("ID del servidor: "))
                    servicio = input("Nombre del servicio: ").strip().lower()
                    nuevo_estado = input("Nuevo estado (activo/inactivo): ").strip().lower()
                    cambiar_estado_servicio(SERVIDORES, id_srv, servicio, nuevo_estado)
                    print("Estado del servicio actualizado correctamente.")
                except ValueError as e:
                    print(f"Error: {e}")

            case _:
                print("Opción no válida.")


if __name__ == "__main__":
    # Puedes descomentar estas pruebas rápidas o lanzar menu() directamente:
    # mostrar_inventario(SERVIDORES)
    # print("Inactivos en encendidos:", contar_servicios_inactivos(SERVIDORES))
    menu()
