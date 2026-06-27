Sistema Básico de Gestión de Restaurante_app
Nombre del estudiante

Cesar Joel Santi Guatatuca

Descripción del sistema

Este proyecto consiste en un sistema básico de gestión de un restaurante desarrollado en Python utilizando Programación Orientada a Objetos (POO). El sistema permite registrar productos y clientes mediante clases, objetos y listas, organizando el código en módulos para facilitar su comprensión y mantenimiento.

Estructura del proyecto
Repositorio GitHub/
├── restaurante_app/
│   ├── modelos/
│   │   ├── __init__.py
│   │   ├── producto.py
│   │   └── cliente.py
│   ├── servicios/
│   │   ├── __init__.py
│   │   └── restaurante.py
│   └── main.py
└── README.md
Descripción de cada archivo
modelos/producto.py: Contiene la clase Producto, que representa los productos disponibles en el restaurante.
modelos/cliente.py: Contiene la clase Cliente, que representa los clientes registrados.
servicios/restaurante.py: Contiene la clase Restaurante, encargada de administrar las listas de productos y clientes.
main.py: Archivo principal donde se crean los objetos, se agregan al restaurante y se muestran los datos registrados.
README.md: Describe el proyecto, su estructura y las características principales.
Tipos de datos utilizados

En las clases se utilizaron los siguientes tipos de datos básicos:

str: Para almacenar nombres, categorías y teléfonos.
int: Para representar la edad de los clientes.
float: Para almacenar el precio de los productos.
bool: Para indicar si un producto está disponible y si un cliente es frecuente.
list: Para almacenar múltiples objetos de tipo Producto y Cliente dentro de la clase Restaurante.
Características implementadas
Programación Orientada a Objetos.
Uso de clases y objetos.
Constructores mediante __init__().
Método especial __str__().
Uso de listas para almacenar objetos.
Importaciones entre módulos.
Identificadores descriptivos.
Organización modular del proyecto.
Comentarios explicativos en el código.
Reflexión

El uso de identificadores descriptivos facilita la lectura y comprensión del código, permitiendo que otros desarrolladores entiendan fácilmente la función de cada variable, clase y método. La selección adecuada de los tipos de datos mejora la organización de la información y reduce errores durante la ejecución del programa. Además, el uso de listas permite administrar varios objetos de forma eficiente, mientras que una estructura modular hace que el proyecto sea más ordenado, reutilizable y fácil de mantener.

Cómo ejecutar el proyecto
Descargar o clonar el repositorio.
Abrir la carpeta restaurante_app en Visual Studio Code.
Ejecutar el archivo principal con el siguiente comando:
python main.py
Resultado esperado

Al ejecutar el programa se mostrará en la consola la información de los productos y clientes registrados en el sistema del restaurante.