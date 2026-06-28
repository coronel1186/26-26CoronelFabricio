class Producto:
    """Clase que representa un producto o plato del restaurante"""

    def __init__(self, codigo: int, nombre: str, precio: float, disponible: bool):
        self.codigo: int = codigo
        self.nombre: str = nombre
        self.precio: float = precio
        self.disponible: bool = disponible

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "No disponible"
        return f"Código: {self.codigo:03d} | Nombre: {self.nombre} | Precio: ${self.precio:.2f} | Estado: {estado}"
    