# Sistema de Gestión de Restaurante 🍽️

**Estudiante:** Genesis Lineth Velastegui Reina  
**Asignatura:** Programación Orientada a Objetos  
**Semana:** 5 - Organización Modular y Tipos de Datos  

---

## 📝 Descripción del Sistema
Este proyecto implementa un sistema básico y modular para la gestión interna de un restaurante mediante el paradigma de Programación Orientada a Objetos (POO) en Python. El sistema permite modelar los componentes clave de un negocio gastronómico: los productos del menú (`Producto`) y los consumidores (`Cliente`). A través de un servicio centralizador (`Restaurante`), el programa es capaz de almacenar, clasificar y mostrar en la consola la información de los objetos de manera estructurada.

---

## 📂 Estructura del Proyecto
El proyecto se organiza estrictamente bajo la arquitectura modular requerida para asegurar la correcta separación de responsabilidades:

```text
semana5/
├── restaurante_app/
│   ├── modelos/
│   │   ├── __init__.py      # Define la carpeta como paquete de modelos
│   │   ├── producto.py      # Estructura de los platos o bebidas
│   │   └── cliente.py       # Estructura de los datos de usuarios
│   ├── servicios/
│   │   ├── __init__.py      # Define la carpeta como paquete de servicios
│   │   └── restaurante.py   # Lógica de gestión y almacenamiento de listas
│   └── main.py              # Punto de arranque y control del sistema
└── README.md                # Documentación del repositorio
📊 Tipos de Datos UtilizadosCada clase implementa fuertemente anotaciones de tipo (Type Hinting) y hace uso de variables con propósitos específicos:ClaseAtributoTipo de DatoDescripciónProductonombrestrNombre del platillo o bebida.preciofloatValor monetario del producto.stockintCantidad física disponible en cocina.disponibleboolEstado lógico de disponibilidad en el menú.ClientenombrestrNombre y apellido del comensal.edadintEdad del cliente.telefonostrNúmero de contacto.activoboolEstado del cliente en el registro interno.Restauranteproductoslist[Producto]Tipo Compuesto: Lista para almacenar múltiples objetos Producto.clienteslist[Cliente]Tipo Compuesto: Lista para almacenar múltiples objetos Cliente.
🧠 Reflexión Académica
1. Importancia de Identificadores Descriptivos y Buenas PrácticasUtilizar nombres claros y convenciones estándar (PascalCase para clases y snake_case para variables/métodos) es fundamental para la legibilidad del software. Reemplazar variables genéricas como x o dato por identificadores explícitos como precio o registrar_cliente permite que cualquier desarrollador entienda el propósito del código de inmediato, reduciendo drásticamente el tiempo de mantenimiento y asimilación del programa.
2. Uso de Tipos de Datos AdecuadosAsignar el tipo de dato correcto (como float para precios o bool para estados lógicos) garantiza la integridad del sistema. Esto evita errores operacionales matemáticos o lógicos graves en fases avanzadas del software, logrando que el comportamiento de los objetos refleje fielmente las restricciones y la naturaleza del negocio real.
3. Utilidad de las Listas en Proyectos ModularesDentro de un entorno POO, los tipos de datos compuestos como las listas (list) actúan como contenedores dinámicos indispensables. Permiten que clases de servicio manipulen colecciones enteras de datos en memoria sin acoplar los archivos entre sí. Esto facilita que el sistema sea escalable y modular, interactuando fluidamente a través de importaciones limpias que conectan los modelos con los servicios sin generar redundancia de código.