TAREAS = [

    {"id": "BK01", "servidor": "web01", "destino": "NAS-01", "tipo": "completa", "frecuencia": "diaria", "tamano_gb": 12, "estado": "correcta", "duracion_min": 22, "activa": True},
    {"id": "BK02", "servidor": "db01", "destino": "NAS-02", "tipo": "incremental", "frecuencia": "diaria", "tamano_gb": 24, "estado": "fallida", "duracion_min": None, "activa": True},
    {"id": "BK03", "servidor": "dns01", "destino": "USB-01", "tipo": "completa", "frecuencia": "semanal", "tamano_gb": 2, "estado": "correcta", "duracion_min": 8, "activa": True},
    {"id": "BK04", "servidor": "app01", "destino": "NAS-01", "tipo": "incremental", "frecuencia": "diaria", "tamano_gb": 15, "estado": "pendiente", "duracion_min": None, "activa": True},
    {"id": "BK05", "servidor": "files01", "destino": "NAS-02", "tipo": "completa", "frecuencia": "semanal", "tamano_gb": 30, "estado": "correcta", "duracion_min": 54, "activa": True},
    {"id": "BK06", "servidor": "proxy01", "destino": "USB-01", "tipo": "incremental", "frecuencia": "diaria", "tamano_gb": 5, "estado": "fallida", "duracion_min": None, "activa": True},
    {"id": "BK07", "servidor": "monitor01", "destino": "NAS-01", "tipo": "incremental", "frecuencia": "semanal", "tamano_gb": 4, "estado": "correcta", "duracion_min": 11, "activa": False},
    {"id": "BK08", "servidor": "intranet01", "destino": "NAS-02", "tipo": "completa", "frecuencia": "diaria", "tamano_gb": 9, "estado": "pendiente", "duracion_min": None, "activa": True},
]

ALMACENES = {
    "NAS-01": {"capacidad_gb": 120, "ocupado_gb": 78},
    "NAS-02": {"capacidad_gb": 90, "ocupado_gb": 75},
    "USB-01": {"capacidad_gb": 50, "ocupado_gb": 23},
}
