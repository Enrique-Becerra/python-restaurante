from modelos.producto import Producto
from modelos.usuario import Usuario


class Restaurante:
    """Administra los productos y usuarios."""

    def __init__(self) -> None:
        self.productos: list[Producto] = []
        self.usuarios: list[Usuario] = []

    def registrar_producto(
        self,
        producto: Producto
    ) -> bool:
        """Registra un producto."""

        if self.buscar_producto(producto.codigo):
            return False

        self.productos.append(producto)
        return True

    def cargar_productos(
        self,
        productos: list[Producto]
    ) -> None:
        """Carga productos recuperados del archivo."""

        self.productos.clear()

        for producto in productos:
            self.registrar_producto(producto)

    def buscar_producto(
        self,
        codigo: str
    ) -> Producto | None:
        """Busca un producto por código."""

        codigo = codigo.strip().upper()

        for producto in self.productos:
            if producto.codigo == codigo:
                return producto

        return None

    def actualizar_producto(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float
    ) -> bool:
        """Actualiza un producto."""

        producto = self.buscar_producto(codigo)

        if producto is None:
            return False

        producto.nombre = Producto.validar_nombre(nombre)
        producto.categoria = Producto.validar_categoria(
            categoria
        )
        producto.precio = Producto.validar_precio(precio)

        return True

    def eliminar_producto(
        self,
        codigo: str
    ) -> bool:
        """Elimina un producto."""

        producto = self.buscar_producto(codigo)

        if producto is None:
            return False

        self.productos.remove(producto)
        return True

    def listar_productos(self) -> list[Producto]:
        """Retorna los productos."""

        return self.productos

    def registrar_usuario(
        self,
        usuario: Usuario
    ) -> bool:
        """Registra un usuario."""

        for usuario_registrado in self.usuarios:

            if (
                usuario_registrado.identificacion
                == usuario.identificacion
            ):
                return False

        self.usuarios.append(usuario)
        return True

    def listar_usuarios(self) -> list[Usuario]:
        """Retorna los usuarios."""

        return self.usuarios