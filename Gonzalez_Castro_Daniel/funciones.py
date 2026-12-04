#APARTADO 1
def main(tareas, almacenes):
    while True:
        print("\n=== CENTRO DE CONTROL DE COPIAS ===")
        print("1. Listar todas las tareas")
        print("2. Buscar una tarea por ID")
        print("3. Filtrar tareas por estado")
        print("4. Consultar almacenes")
        print("5. Mostrar alertas")
        print("0. Salir")

        opcion = input("Opción: ").strip()
        print("---")

        match opcion:
            case "0":
                print("Fin del programa.")
                break
            case "1":
                mostrar_tareas(tareas)
            case "2":
                identificador = input("ID: ").lower().strip()
                res = buscar_tarea(tareas, identificador)
                mostrar_tareas([res])
            case "3":
                try:
                    estado = input("Estado: ").lower().strip()
                    res = filtar_por_estado(tareas, estado)
                    mostrar_tareas(res)
                except ValueError as error:
                    print(f"Error: {error}")
            case "4":
                mostrar_almacenes(almacenes)
            case "5":
                mostrar_alertas(tareas, almacenes)
            case _:
                print("Opción no válida.")

if __name__ == "__main__":
    main()

#APARTADO 2

def mostrar_tareas(tareas):
    print("-"*70)
    print(f"{'ID':<5}{'SERVIDOR':<12}{'DESTINO':<16}{'ESTADO':<12}{'GB':<5}{'ACTIVA'}")
    print("-"*70)
    for x in tareas:
        if x['activa']:
            activa = f"Sí"
        else:
            activa = f"No"
        print(f"{x['id']:<5}{x['servidor']:<12}{x['destino']:<16}{x['estado']:<12}{x['tamano_gb']:<5}{activa}")

# APARTADO 3
def buscar_tarea(tareas, identificador):
    for x in tareas:
        if x["id"].lower() == identificador.lower():
            return x
    return None

# APARTADO 4
def filtar_por_estado(tareas, estado):
    if not tareas:
        raise ValueError("La lista no puede estar vacía")
    return [ x for x in tareas if x['estado'].lower() == estado.lower().strip() ]


# APARTADO 5
def mostrar_almacenes(almacenes):
    if almacenes:
        print(f"{'ALMACÉN':<10}{'CAP.':<5}{'USADO':<10}{'LIBRE':<10}{'OCUP.':<10}")
        print("-"*70)
        for x in almacenes:
            capacidad_gb = almacenes[x]["capacidad_gb"]
            ocupado_gb = almacenes[x]["ocupado_gb"]
            gb_libres = capacidad_gb - ocupado_gb
            porcentaje_ocupacion = f"{((ocupado_gb * 100) / capacidad_gb):.1f}%"
        
            print(f"{x:<10}{capacidad_gb:<5}{ocupado_gb:<10}{gb_libres:<10}{porcentaje_ocupacion:<10}")
    else:
        print("La lista esta  vacia")

# APARTADO06
def generar_alertas(tareas, almacenes, umbral=60):
    alertas = []
    for x in tareas:
        if x['activa']:
            if x['estado'] == "fallida":
                alertas.append({
                    "id": x["id"],
                    "servidor": x["servidor"],
                    "mensaje": f"{x['id']}: última copia fallida ({x['servidor']})"
                })
    for x in almacenes:
        capacidad_gb = almacenes[x]["capacidad_gb"]
        ocupado_gb = almacenes[x]["ocupado_gb"]
        gb_libres = capacidad_gb - ocupado_gb
        porcentaje_ocupacion = int((ocupado_gb * 100) / capacidad_gb)
        if porcentaje_ocupacion >= umbral:
            alertas.append({
              "almacen": x,
              "tipo": "ocupación alta",
              "mensaje": f"{x}: ocupación alta ({porcentaje_ocupacion}%)",
            })
    for x in tareas:
        if x["activa"]:
            for almacen in almacenes:
                capacidad_gb = almacenes[almacen]["capacidad_gb"]
                ocupado_gb = almacenes[almacen]["ocupado_gb"]
                gb_libres = capacidad_gb - ocupado_gb
                if x['destino'] == almacen and x['tamano_gb'] > gb_libres:
                    alertas.append({
                        "almacen": x,
                        "tipo": "ocupación alta",
                        "mensaje": f"{x['id']}: sin espacio en {almacen} (necesita {x['tamano_gb']}GB; hay {gb_libres}GB)",
                    })

    return alertas

def mostrar_alertas(tareas, almacenes):
    alertas = generar_alertas(tareas, almacenes, umbral=60)
    contador = 1
    for x in alertas:
        print(f"{contador}. {x['mensaje']}")
        contador += 1

