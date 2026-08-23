import json
from pathlib import Path

from modelos.producto import Producto


class ArchivoServicio:
    """Servicio encargado de guardar y cargar productos."""

    def __init__(self, ruta_archivo: str) -> None:
        self.ruta_archivo = Path(ruta_archivo)

    def guardar_productos(
        self,
        productos: list[Producto]
    ) -> None:
        """Guarda los productos en formato JSON."""

        datos = []

        for producto in productos:
            datos.append(producto.to_dict())

        try:
            self.ruta_archivo.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            with self.ruta_archivo.open(
                "w",
                encoding="utf-8"
            ) as archivo:

                json.dump(
                    datos,
                    archivo,
                    indent=4,
                    ensure_ascii=False
                )

        except PermissionError as error:
            raise PermissionError(
                "No existen permisos para escribir "
                "productos.json."
            ) from error

    def cargar_productos(self) -> list[Producto]:
        """Carga los productos desde el archivo JSON."""

        try:
            with self.ruta_archivo.open(
                "r",
                encoding="utf-8"
            ) as archivo:

                datos = json.load(archivo)

        except FileNotFoundError:
            print(
                "\nNo existe productos.json."
                " Se iniciará con una lista vacía."
            )
            return []

        except json.JSONDecodeError:
            print(
                "\nError: productos.json no contiene "
                "un JSON válido."
            )
            return []

        except PermissionError:
            print(
                "\nError: no existen permisos suficientes "
                "para leer productos.json."
            )
            return []

        if not isinstance(datos, list):
            print(
                "\nError: productos.json debe contener "
                "una lista."
            )
            return []

        productos = []

        for registro in datos:

            try:
                producto = Producto(
                    registro["codigo"],
                    registro["nombre"],
                    registro["categoria"],
                    float(registro["precio"])
                )

                productos.append(producto)

            except KeyError as error:
                print(
                    "\nRegistro incompleto."
                    f" Falta la clave: {error}"
                )

            except (ValueError, TypeError) as error:
                print(
                    "\nRegistro inválido."
                    f" Detalle: {error}"
                )

        return productos