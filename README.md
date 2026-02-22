# Sistema de Gestión de Inventarios (V2)

## Descripción del Proyecto
Este proyecto es una versión mejorada del sistema de gestión de inventarios desarrollado en Python. La actualización principal consiste en la integración de **almacenamiento persistente** utilizando archivos de texto (`inventario.txt`) y un robusto **manejo de excepciones** para garantizar que el programa no colapse ante errores del usuario o del sistema.

## Nuevas Características Implementadas

1. **Persistencia de Datos (Archivos):**
   - El sistema carga automáticamente los productos desde `inventario.txt` al iniciar.
   - Si el archivo no existe, el sistema lo crea automáticamente, cumpliendo con los requisitos de la tarea.
   - Cada operación de añadir, actualizar o eliminar sobrescribe el archivo para asegurar que los datos no se pierdan al cerrar el programa.

2. **Manejo de Excepciones (Robustez):**
   - **`FileNotFoundError` / `PermissionError`:** El sistema captura errores si el archivo no existe en lecturas forzadas o si el sistema operativo deniega los permisos de escritura.
   - **`ValueError`:** Se implementó en los menús interactivos para capturar errores de tipo de dato (por ejemplo, si el usuario ingresa letras en los campos de cantidad o precio).
   - **`Exception`:** Un bloque general captura errores inesperados durante la lectura del archivo para evitar que el programa se detenga abruptamente.

3. **Interfaz de Consola Amigable:**
   - Mensajes claros de confirmación (`>>> Éxito`) o de error (`>>> Error`) guían al usuario en cada paso.

## Estructura del Código
- `Producto`: Clase que modela los datos de cada ítem en el inventario.
- `Inventario`: Clase que maneja la lógica de negocio (CRUD) y la lectura/escritura del archivo `.txt`.
- `ejecutar_menu()`: Función principal que despliega la interfaz interactiva.

## Cómo Ejecutarlo
Para correr el programa, simplemente ejecuta el archivo principal desde la terminal:
`python main.py`