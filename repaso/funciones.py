import requests
URL_PRODUCTOS = "https://dummyjson.com/products"

def obtener_productos(limite=500, skip=0):
    """Consulta DummyJSON y devuelve la lista 'products'.

    Propaga RequestException si falla HTTP o la conexión y ValueError si
    la respuesta no contiene la estructura esperada.
    """
    if not isinstance(limite, int) or isinstance(limite, bool) or limite <= 0:
        raise ValueError("El límite debe ser un entero positivo")

    respuesta = requests.get(
        URL_PRODUCTOS,
        params={"limit": limite},
        timeout=10,
    )
    respuesta.raise_for_status() #  Si servidor devuelve error lanza excepción HTTPError
    datos = respuesta.json()

    if not isinstance(datos, dict) or not isinstance(datos.get("products"), list):
        raise ValueError("Respuesta inesperada: falta la lista 'products'")

    return datos["products"]

def mostrar_productos(productos):
    # HAY QUE HACER PRIMERO UNA COMPROBACION DE SI LA LISTA ESTA VACIO O NO
    lista = obtener_productos()
    if lista == []:
        print("La lista no existe")
    else:
        print("-"*80)
        print(f"{"ID":<5}{"PRODUCTO":<30}{"CATEGORIA":<15}{"PRECIO":<15}{"STOCK":<15}")
        print("-"*80)
        for x in productos:
            print(f"{x["id"]:<5}{x["title"]:<30}{x["category"]:<15}{x["price"]:<15}{x["stock"]:<15}")

def buscar_por_titulo(productos, texto):
    return [x for x in productos if texto.lower().strip() in x["title"].lower().strip()]


def filtrar_productos(productos, categoria=None, precio_max=None, solo_disponibles=False):
    lista = []
    for x in productos:
        if categoria != None:
            categoria = categoria.strip()
        if ( (categoria == None or x["category"] == categoria )
            and (precio_max == None or x["price"] < precio_max)
            and (solo_disponibles == False or x["stock"] > 0) 
            ):
            lista.append(x)
    return lista
        
def calcular_estadisticas(productos):
    total = len(productos)
    suma = 0
    stock = 0
    precio_medio = 0
    mas_caro = None
    unidades_en_stock = 0
    por_categoria = { }

    if total != 0:
        mas_caro = productos[0] # Esto nos dará el que precio mayor
        for x in productos:
            suma=+ x["price"]
            stock=+ x["stock"]
            if (mas_caro["price"] < x["price"]):
                mas_caro = x
            categoria = x["category"]
            por_categoria[categoria] = por_categoria.get(categoria, 0) +1
        
    precio_medio = suma / total
    res = {
        "total": total,
        "precio_medio": precio_medio,
        "stock": stock,
        "mas_caro": mas_caro
    }    
    return res



# Apartado 5
def analizar_reviews(producto):
    review = producto.get("reviews", []) # .get() si no le indicas que te devuelva una lista vacia su valor por defecto es None.
    num_reviews = len(review)

    diccionario = {
        "num_reviews": num_reviews,
        "media_reviews": None,
        "positivas": 0
    }

    if num_reviews != 0:
        suma = 0 
        positivas = 0
        for x in review:
            suma+= x["rating"]
            if x["rating"] >= 4:
                positivas += 1
        media_reviews = round(suma / num_reviews, 2) 
    
        diccionario = {
            "num_reviews": num_reviews,
            "media_reviews": media_reviews,
            "positivas": positivas
        }
    return diccionario

# def mostrar_ficha(producto):


def generar_alertas(productos, umbral=5):
    alertas = []
    for x in productos:
        if x["stock"] == 0:
            alerta = {
                "id_producto": x["id"],
                "titulo": x["title"],
                "tipo": "AGOTADO",
                "mensaje": "Sin unidades del producto"
            }
            alertas.append(alerta)
        elif x["stock"] <= umbral:
            alerta = {
                "id_producto": x["id"],
                "titulo": x["title"],
                "tipo": "STOCK_BAJO",
                "mensaje": "Pocas unidades del producto"
            }
            alertas.append(alerta)
        
        if x["rating"] < 3:
            alerta = {
                "id_producto": x["id"],
                "titulo": x["title"],
                "tipo": "VALORACION BAJA",
                "mensaje": f"Valoracion {x["rating"]} baja"
            }
            alertas.append(alerta)
    return alertas


