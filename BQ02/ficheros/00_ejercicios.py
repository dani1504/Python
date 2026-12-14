# EJERCICIO 1
# FICHERO = "mi_log.txt"
# nombre= input("Introduzca su nombre: ")
# mensaje= input("Introduzca un mensaje: ")

# try:     
#     with open(FICHERO, "a") as f:
#         print("Escribiendo datos...")
#         contenido = f.write(f"[{nombre}]: {mensaje} \n")
#         print("Fichero 'mi_log.txt' creado y cerrado.")
# except Exception as e: 
#         print(f"Error: {e}")

#No se pone la excepción de FileNotFoundError ya que si usamos el modo añadir si el fichero no existe lo que hace es crearlo.
# EJERCICIO 2
# Lector de Configuración: Usando el fichero config.ini utilizado, 
# escriba un script que lea el fichero línea por línea. Debe imprimir solo la línea que contiene la "ip".
# Contador de Líneas: Escribe un script que lea el fichero config.ini (o mi_log.txt si ya lo has creado). 
# El script debe contar cuántas líneas tiene el fichero sin usar .read(). Al final, debe imprimir: El fichero tiene X líneas.

FICHERO = "config.ini"
contador = 0
try:
    with open(FICHERO, "r") as f:
        for linea in f:
            if "ip" in linea:
                lista = linea.split("=") # PARA CORTAR Y GENERAR UNA LISTA DE LO QUE NECESITO.
                ip = lista[1]
                print(f"IP: {ip.strip()}")
            contador += 1
        print(f"Número de lineas: {contador}")
except Exception as e:
    print(f"Error: {e}")
