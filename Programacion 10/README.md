# restaurante_app - Semana 10

## Manejo de archivos, excepciones y persistencia JSON

### Nombre del estudiante

Enrique Becerra

## Descripción

El proyecto restaurante_app corresponde a un sistema de administración básica de productos y usuarios de un restaurante.

Para la Semana 10 se incorporó la persistencia de productos mediante un archivo JSON, además del manejo de archivos y excepciones.

El sistema permite registrar, listar, buscar, actualizar y eliminar productos.

Los productos registrados se almacenan en datos/productos.json, permitiendo recuperarlos cuando la aplicación vuelve a ejecutarse.

## Objetivos

* Implementar persistencia de productos mediante JSON.
* Utilizar json.load().
* Utilizar json.dump().
* Utilizar with open().
* Trabajar con codificación UTF-8.
* Reconstruir objetos Producto.
* Controlar excepciones.
* Mantener la arquitectura modular.
* Conservar las validaciones de Producto.

## Estructura

text
restaurante_app/
│
├── datos/
│   └── productos.json
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── usuario.py
│
├── servicios/
│   ├── __init__.py
│   ├── archivo_servicio.py
│   └── restaurante.py
│
├── main.py
│
└── README.md


## Responsabilidades

### Producto

Representa cada producto del restaurante.

Contiene:

* Código.
* Nombre.
* Categoría.
* Precio.

También realiza las validaciones correspondientes y permite convertir el objeto a un diccionario mediante to_dict().

### Usuario

Representa los usuarios del sistema.

En esta semana los usuarios permanecen en memoria y no son almacenados en JSON.

### Restaurante

Administra la colección de productos y usuarios.

Permite:

* Registrar productos.
* Buscar productos.
* Actualizar productos.
* Eliminar productos.
* Listar productos.
* Registrar usuarios.
* Listar usuarios.

### ArchivoServicio

Es responsable de la persistencia de productos.

Utiliza:

* with open()
* json.load()
* json.dump()
* UTF-8

También controla errores relacionados con la lectura y escritura del archivo.

### main.py

Es el punto de inicio de la aplicación.

Se encarga de:

* Mostrar el menú.
* Solicitar datos mediante input().
* Crear los servicios.
* Cargar productos al iniciar.
* Coordinar las operaciones.
* Solicitar el guardado después de modificar productos.

## Archivo productos.json

Los productos se almacenan en:

text
datos/productos.json


Los objetos Producto se convierten en diccionarios antes de guardarse.

Ejemplo:

json
[
    {
        "codigo": "P001",
        "nombre": "Hamburguesa",
        "categoria": "Comida",
        "precio": 5.5
    }
]


Cuando el programa vuelve a ejecutarse, los datos son recuperados mediante json.load().

Posteriormente se crea nuevamente un objeto Producto para cada registro válido.

## Flujo de carga

text
Inicio
   ↓
main.py crea ArchivoServicio
   ↓
Se lee productos.json
   ↓
json.load()
   ↓
Se valida la información
   ↓
Se crean objetos Producto
   ↓
Restaurante recibe los productos
   ↓
El sistema continúa funcionando


## Flujo de guardado

text
Registrar / actualizar / eliminar
              ↓
Restaurante modifica productos
              ↓
ArchivoServicio recibe los productos
              ↓
Producto se convierte en diccionario
              ↓
json.dump()
              ↓
productos.json se actualiza


## Excepciones

### FileNotFoundError

Se controla cuando productos.json todavía no existe.

El programa inicia con una colección vacía.

### JSONDecodeError

Se controla cuando el contenido del archivo no corresponde a un JSON válido.

### PermissionError

Se controla cuando no existen permisos suficientes para leer o escribir el archivo.

### KeyError

Se controla cuando un registro no contiene alguna de las claves necesarias.

### ValueError

Se utiliza para controlar datos inválidos y las validaciones de Producto.

No se utiliza except: pass.

## Ejecución

Abrir la terminal de Visual Studio Code y ejecutar:

bash
python main.py


## Menú

text
1. Registrar producto
2. Listar productos
3. Buscar producto
4. Actualizar producto
5. Eliminar producto
6. Registrar usuario
7. Listar usuarios
8. Salir


## Prueba de persistencia

Para comprobar la persistencia:

1. Ejecutar main.py.
2. Registrar uno o más productos.
3. Verificar datos/productos.json.
4. Cerrar completamente el programa.
5. Ejecutar nuevamente main.py.
6. Listar los productos.
7. Comprobar que los productos anteriores aparecen nuevamente.
8. Actualizar o eliminar un producto.
9. Cerrar el programa.
10. Ejecutarlo nuevamente.
11. Comprobar que el cambio también fue conservado.

## Resultado

La persistencia permite que los productos permanezcan disponibles después de cerrar y volver a iniciar la aplicación.

Los datos almacenados en JSON son utilizados para reconstruir objetos Producto, por lo que el programa continúa trabajando con objetos durante su ejecución.

## Conclusión

La Semana 10 permitió incorporar persistencia de productos mediante JSON al proyecto restaurante_app.

Se mantuvo la arquitectura modular y se separó la responsabilidad de persistencia mediante ArchivoServicio.

Además, se implementó el manejo específico de excepciones y se comprobó que los productos permanecen disponibles después de cerrar y volver a ejecutar el programa.