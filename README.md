# Sistema de Gestión de Inventario y Ventas (Proyecto de Práctica)

> **Estado del proyecto:** En desarrollo / No funcional todavía.  
> Hay archivos como `seed.py`, `main.py` y el `test_db.py` que no he migrado a SQLAlchemy todavia.
> Este repositorio es un espacio personal de práctica y aprendizaje continuo. No es un producto terminado ni está listo para producción.

## Propósito del repositorio

Este proyecto funciona como mi cuaderno de trabajo práctico. A medida que estudio y comprendo nuevos conceptos de desarrollo backend y bases de datos, los voy aplicando e integrando directamente en el código de este sistema de inventario, movimientos de stock y ventas.

## Tecnologías y conceptos que estoy practicando

* **Python 3:** Tipado estático, `dataclasses` para esquemas de datos y manejo de contexto (`__enter__`, `__exit__`).
* **PostgreSQL:** Diseño de bases de datos relacionales, claves foráneas, integridad referencial y transacciones.
* **SQLAlchemy 2.0 (ORM):** Migración desde consultas SQL puras hacia el mapeo objeto-relacional moderno (`Mapped`, `mapped_column`, `select`, `func`, manejo de sesiones y `flush` vs `commit`).
* **Arquitectura y Buenas Prácticas:**
  * Separación de responsabilidades por capas (**Modelos**, **Repositorios** y **Servicios**).
  * Patrón **Repository** para encapsular el acceso a los datos.
  * Patrón **Unit of Work (UoW)** para garantizar transacciones atómicas (todo o nada) y rollbacks automáticos ante errores.

## Estructura actual (en evolución)

* `models/`: Definición de tablas y relaciones (`Product`, `Stock_Movement`, `Sale`, `Sale_Detail`).
* `repositories/`: Consultas y operaciones CRUD encapsuladas por entidad.
* `generators/uow.py`: Implementación del *Unit of Work* como *Context Manager*.
* `services/`: Lógica de negocio y validaciones (cálculo de stock, registro de ventas).

---
*Proyecto en constante refactorización conforme avanza mi aprendizaje.*
