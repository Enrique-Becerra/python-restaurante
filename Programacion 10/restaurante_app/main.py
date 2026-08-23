from modelos.producto import Producto
from modelos.usuario import Usuario

from servicios.archivo_servicio import ArchivoServicio
from servicios.restaurante import Restaurante


RUTA_PRODUCTOS = "datos/productos.json"


def mostrar_menu() -> None:
    """Muestra el menú principal."""

    print("\n========================================")
    print("       SISTEMA DE RESTAURANTE")
    print("========================================")
    print("1. Registrar producto")
    print("2. Listar productos")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Registrar usuario")
    print("7. Listar usuarios")
    print("8. Salir")
    print("========================================")


def registrar_producto(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:
    """Solicita los datos y registra un producto."""

    try:
        print("\n========== REGISTRAR PRODUCTO ==========")

        codigo = input("Código: ")
        nombre = input("Nombre: ")
        categoria = input("Categoría: ")
        precio = float(input("Precio: "))

        producto = Producto(
            codigo,
            nombre,
            categoria,
            precio
        )

        registrado = restaurante.registrar_producto(producto)

        if registrado:
            archivo_servicio.guardar_productos(
                restaurante.listar_productos()
            )

            print("\nProducto registrado correctamente.")

        else:
            print(
                "\nNo se puede registrar."
                " Ya existe un producto con ese código."
            )

    except ValueError as error:
        print(f"\nError: {error}")

    except PermissionError as error:
        print(f"\nError de archivo: {error}")


def listar_productos(
    restaurante: Restaurante
) -> None:
    """Muestra todos los productos."""

    print("\n========== LISTAR PRODUCTOS ==========")

    productos = restaurante.listar_productos()

    if not productos:
        print("No existen productos registrados.")
        return

    for producto in productos:
        print(producto)


def buscar_producto(
    restaurante: Restaurante
) -> None:
    """Busca un producto por código."""

    print("\n========== BUSCAR PRODUCTO ==========")

    codigo = input("Ingrese el código: ")

    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("\nProducto no encontrado.")
    else:
        print("\nProducto encontrado:")
        print(producto)


def actualizar_producto(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:
    """Actualiza un producto."""

    print("\n========== ACTUALIZAR PRODUCTO ==========")

    codigo = input("Ingrese el código del producto: ")

    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("\nProducto no encontrado.")
        return

    try:
        print("\nIngrese los nuevos datos:")

        nombre = input("Nuevo nombre: ")
        categoria = input("Nueva categoría: ")
        precio = float(input("Nuevo precio: "))

        actualizado = restaurante.actualizar_producto(
            codigo,
            nombre,
            categoria,
            precio
        )

        if actualizado:
            archivo_servicio.guardar_productos(
                restaurante.listar_productos()
            )

            print(
                "\nProducto actualizado correctamente."
            )

        else:
            print("\nNo se pudo actualizar el producto.")

    except ValueError as error:
        print(f"\nError: {error}")

    except PermissionError as error:
        print(f"\nError de archivo: {error}")


def eliminar_producto(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:
    """Elimina un producto."""

    print("\n========== ELIMINAR PRODUCTO ==========")

    codigo = input("Ingrese el código del producto: ")

    eliminado = restaurante.eliminar_producto(codigo)

    if eliminado:
        archivo_servicio.guardar_productos(
            restaurante.listar_productos()
        )

        print("\nProducto eliminado correctamente.")

    else:
        print("\nProducto no encontrado.")


def registrar_usuario(
    restaurante: Restaurante
) -> None:
    """Registra un usuario en memoria."""

    print("\n========== REGISTRAR USUARIO ==========")

    try:
        identificacion = input("Identificación: ")
        nombre = input("Nombre: ")

        usuario = Usuario(
            identificacion,
            nombre
        )

        registrado = restaurante.registrar_usuario(usuario)

        if registrado:
            print("\nUsuario registrado correctamente.")
        else:
            print(
                "\nYa existe un usuario "
                "con esa identificación."
            )

    except ValueError as error:
        print(f"\nError: {error}")


def listar_usuarios(
    restaurante: Restaurante
) -> None:
    """Muestra los usuarios registrados."""

    print("\n========== LISTAR USUARIOS ==========")

    usuarios = restaurante.listar_usuarios()

    if not usuarios:
        print("No existen usuarios registrados.")
        return

    for usuario in usuarios:
        print(usuario)


def cargar_productos(
    restaurante: Restaurante,
    archivo_servicio: ArchivoServicio
) -> None:
    """Carga los productos almacenados en JSON."""

    productos = archivo_servicio.cargar_productos()

    restaurante.cargar_productos(productos)

    cantidad = len(restaurante.listar_productos())

    print(
        f"\nProductos cargados desde JSON: {cantidad}"
    )


def main() -> None:
    """Función principal del programa."""

    restaurante = Restaurante()

    archivo_servicio = ArchivoServicio(
        RUTA_PRODUCTOS
    )

    cargar_productos(
        restaurante,
        archivo_servicio
    )

    while True:

        mostrar_menu()

        opcion = input(
            "Seleccione una opción: "
        ).strip()

        if opcion == "1":

            registrar_producto(
                restaurante,
                archivo_servicio
            )

        elif opcion == "2":

            listar_productos(
                restaurante
            )

        elif opcion == "3":

            buscar_producto(
                restaurante
            )

        elif opcion == "4":

            actualizar_producto(
                restaurante,
                archivo_servicio
            )

        elif opcion == "5":

            eliminar_producto(
                restaurante,
                archivo_servicio
            )

        elif opcion == "6":
            registrar_usuario(
                restaurante,
                archivo_servicio
            )
            

        elif opcion == "7":

            listar_usuarios(
                restaurante
            )

        elif opcion == "8":

            print("\n========================================")
            print("     PROGRAMA FINALIZADO")
            print("========================================")
            break

        else:

            print(
                "\nOpción inválida."
                " Seleccione una opción del 1 al 8."
            )


if __name__ == "__main__":
    main()