class Producto:
    """Representa un producto del restaurante."""

    def __init__(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float
    ) -> None:
        self.codigo = self.validar_codigo(codigo)
        self.nombre = self.validar_nombre(nombre)
        self.categoria = self.validar_categoria(categoria)
        self.precio = self.validar_precio(precio)

    @staticmethod
    def validar_codigo(codigo: str) -> str:
        codigo = codigo.strip()

        if not codigo:
            raise ValueError("El código no puede estar vacío.")

        return codigo.upper()

    @staticmethod
    def validar_nombre(nombre: str) -> str:
        nombre = nombre.strip()

        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")

        return nombre.title()

    @staticmethod
    def validar_categoria(categoria: str) -> str:
        categoria = categoria.strip()

        if not categoria:
            raise ValueError(
                "La categoría no puede estar vacía."
            )

        return categoria.title()

    @staticmethod
    def validar_precio(precio: float) -> float:
        if precio <= 0:
            raise ValueError(
                "El precio debe ser mayor que cero."
            )

        return precio

    def to_dict(self) -> dict:
        """Convierte el producto en un diccionario."""
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "categoria": self.categoria,
            "precio": self.precio
        }

    def mostrar_informacion(self) -> str:
        return (
            f"Código: {self.codigo} | "
            f"Nombre: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f}"
        )

    def _str_(self) -> str:
        return self.mostrar_informacion()