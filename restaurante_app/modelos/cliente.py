class Cliente:
    """Clase que representa a un cliente registrado en el sistema"""

    def __init__(self, id_cliente: int, nombre: str, telefono: str, es_frecuente: bool):
        self.id_cliente: int = id_cliente
        self.nombre: str = nombre
        self.telefono: str = telefono
        self.es_frecuente: bool = es_frecuente

    def __str__(self) -> str:
        tipo = "Cliente frecuente" if self.es_frecuente else "Cliente ocasional"
        return f"ID: {self.id_cliente} | Nombre: {self.nombre} | Teléfono: {self.telefono} | {tipo}" 