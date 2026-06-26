
class Producto:
    def __init__(self, nombre: str, precio: float, stock: int, disponible: bool):
        # Atributos con tipos de datos básicos requeridos
        self.nombre: str = nombre
        self.precio: float = precio
        self.stock: int = stock
        self.disponible: bool = disponible

    def __str__(self) -> str:
        # Método especial para representar el objeto como texto
        estado = "Disponible" if self.disponible else "Agotado"
        return f"🍽️ {self.nombre} | Precio: ${self.precio:.2f} | Stock: {self.stock} | Estado: {estado}"