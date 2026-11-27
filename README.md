# Sistema de Inventario

Aplicación de consola en Python para gestionar el inventario de productos, con persistencia en una base de datos SQLite. Permite registrar, listar, buscar, actualizar y eliminar productos, además de generar un reporte de stock bajo.

Proyecto final del curso **Python Inicial** de **Talento Tech**, dictado por el profesor **Gustavo Ovejero**.

## Funcionalidades

- **Registrar productos**: alta de un producto con nombre, descripción, cantidad, precio y categoría.
- **Listar productos**: visualización de todos los productos registrados.
- **Buscar producto**: búsqueda por ID y, opcionalmente, por nombre o categoría.
- **Actualizar producto**: modificación de los datos de un producto existente mediante su ID.
- **Eliminar producto**: baja de un producto mediante su ID.
- **Reporte de stock bajo**: listado de los productos cuya cantidad es igual o inferior a un límite indicado por el usuario.

## Requisitos

- Python 3.8 o superior
- [colorama](https://pypi.org/project/colorama/) (para los colores en la terminal)

## Instalación

1. Cloná el repositorio:

   ```bash
   git clone https://github.com/TU-USUARIO/TU-REPO.git
   cd TU-REPO