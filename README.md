# CRUD de Gestión de Productos (Python + PostgreSQL)

Sistema básico de inventario desarrollado para la gestión de productos, permitiendo operaciones de creación, consulta, actualización e inhabilitación (Soft Delete).

## Características
* **Conexión Robusta:** Uso de psycopg2 para interactuar con PostgreSQL.
* **Soft Delete:** Los productos no se borran, se marcan como inactivos (status 0).
* **Validaciones:** Control de errores para entradas de datos (evita cierres por algun error logico o de interpretacion).

## Tecnologías utilizadas
* **Lenguaje:** Python 3
* **Base de Datos:** PostgreSQL
* **Sistema Operativo:** Linux Mint

## Requisitos e Instalación
1. Clonar el repositorio:
   `git clone git@github.com:EnriqueJuarez23/CRUD-Productos.git`
2. Instalar dependencias:
   `sudo apt install python3-psycopg2`
   `sudo apt install python3`
   `sudo apt install postgresql`
3. Configurar la base de datos en `ConexionProductos.py` con tus credenciales.
