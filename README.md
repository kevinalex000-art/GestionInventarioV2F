Gemini ha dicho
¡Excelente, Kevin! Viendo tus capturas, el sistema ya es completamente funcional: el archivo inventario.txt se genera correctamente y los datos se guardan con el formato esperado.

Para que tu repositorio de GitHub se vea impecable y profesional, aquí tienes el contenido que puedes copiar y pegar en un archivo llamado README.md.

Sistema de Gestión de Inventario Mejorado (Python)
Este proyecto es un sistema de gestión de inventarios desarrollado en Python que permite administrar productos con persistencia de datos en archivos de texto local y un manejo robusto de excepciones para garantizar la integridad de la información.

🚀 Características
Persistencia de Datos: Los productos se almacenan automáticamente en inventario.txt.

Carga Automática: Al iniciar, el sistema reconstruye el inventario desde el archivo físico.

Manejo de Excepciones: Implementación de bloques try-except para gestionar:

FileNotFoundError: Crea el archivo automáticamente si no existe.

PermissionError: Gestiona errores de acceso al disco.

ValueError: Filtra datos corruptos o entradas de usuario inválidas.

Interfaz de Consola: Notificaciones en tiempo real sobre el éxito o fallo de cada operación.

🛠️ Tecnologías Utilizadas
Lenguaje: Python 3.14

IDE: PyCharm

Persistencia: Manejo de archivos planos (.txt)

📋 Guía de Pruebas Realizadas
Para asegurar la calidad del software, se ejecutaron las siguientes pruebas:

Prueba de Autocreación: Se eliminó el archivo inventario.txt y se verificó que el sistema lo generara de nuevo sin errores.

Prueba de Integridad: Se añadieron productos (ej. "TECLADO") y se comprobó su registro correcto en el archivo físico.

Prueba de Robustez: Se ingresaron letras en campos numéricos y se validó que el sistema capturara el error mediante ValueError, solicitando la entrada correcta al usuario.

Prueba de Carga: Se cerró y reinició la aplicación, verificando que los productos registrados previamente se listaran correctamente sin necesidad de reingresarlos.

✒️ Autor
Kevin Alexander Ramos Cabrera

