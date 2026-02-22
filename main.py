import os


# =============================================================================
# 1. CLASE PRODUCTO
# =============================================================================
class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        self.id_producto = id_producto
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def __str__(self):
        """Formato visual para la consola."""
        return f"ID: {self.id_producto:5} | Nombre: {self.nombre:15} | Stock: {self.cantidad:5} | Precio: ${self.precio:8.2f}"

    def to_line(self):
        """Formato de texto para guardar en el archivo .txt"""
        return f"{self.id_producto},{self.nombre},{self.cantidad},{self.precio}\n"


# =============================================================================
# 2. CLASE INVENTARIO (Lógica de Archivos y Excepciones)
# =============================================================================
class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = []
        # Requisito: Carga automática al iniciar
        self.cargar_desde_archivo()

    def cargar_desde_archivo(self):
        """Carga productos desde el archivo manejando errores de existencia y formato."""
        try:
            # Requisito: Si no existe, se crea automáticamente
            if not os.path.exists(self.archivo):
                with open(self.archivo, 'w') as f:
                    pass
                print(f"[SISTEMA] Archivo '{self.archivo}' no encontrado. Se ha creado uno nuevo.")
                return

            with open(self.archivo, 'r') as f:
                self.productos = []
                for linea in f:
                    linea = linea.strip()
                    if not linea: continue

                    try:
                        # Requisito: Manejo de datos corruptos por línea
                        id_p, nom, cant, prec = linea.split(',')
                        nuevo_p = Producto(id_p, nom, int(cant), float(prec))
                        self.productos.append(nuevo_p)
                    except (ValueError, IndexError):
                        print(f"[ADVERTENCIA] Omitiendo línea con formato inválido.")

            print(f"[SINCRO] Se cargaron {len(self.productos)} productos exitosamente.")

        except PermissionError:
            print("[ERROR] No tienes permisos para leer el archivo de inventario.")
        except Exception as e:
            print(f"[ERROR INESPERADO] {e}")

    def guardar_en_archivo(self):
        """Sobrescribe el archivo con la lista actual de productos."""
        try:
            with open(self.archivo, 'w') as f:
                for p in self.productos:
                    f.write(p.to_line())
            return True
        except PermissionError:
            print("[ERROR] Permiso denegado para escribir en el disco.")
            return False
        except Exception as e:
            print(f"[ERROR AL GUARDAR] {e}")
            return False

    def añadir_producto(self, producto):
        """Agrega un producto y notifica el éxito de la operación en archivo."""
        if any(p.id_producto == producto.id_producto for p in self.productos):
            print(f"[FALLO] Ya existe un producto con el ID {producto.id_producto}.")
            return

        self.productos.append(producto)
        if self.guardar_en_archivo():
            print(f"[ÉXITO] Producto '{producto.nombre}' añadido y sincronizado en archivo.")

    def actualizar_producto(self, id_p, nueva_cantidad=None, nuevo_precio=None):
        """Actualiza valores y refleja cambios en el archivo."""
        for p in self.productos:
            if p.id_producto == id_p:
                if nueva_cantidad is not None: p.cantidad = nueva_cantidad
                if nuevo_precio is not None: p.precio = nuevo_precio
                if self.guardar_en_archivo():
                    print(f"[ÉXITO] Producto ID {id_p} actualizado en el archivo.")
                return
        print("[ERROR] Producto no encontrado.")

    def eliminar_producto(self, id_p):
        """Elimina de la lista y actualiza el archivo."""
        for p in self.productos:
            if p.id_producto == id_p:
                self.productos.remove(p)
                if self.guardar_en_archivo():
                    print(f"[ÉXITO] Producto ID {id_p} eliminado del archivo correctamente.")
                return
        print("[ERROR] No se pudo eliminar: ID inexistente.")

    def mostrar_inventario(self):
        """Muestra el estado actual del inventario."""
        print("\n" + "=" * 60)
        print(f"{'INVENTARIO COMPLETO':^60}")
        print("=" * 60)
        if not self.productos:
            print("El inventario está vacío.")
        else:
            for p in self.productos:
                print(p)
        print("=" * 60)


# =============================================================================
# 3. INTERFAZ DE USUARIO (Menú Principal)
# =============================================================================
def menu():
    sistema = Inventario()

    while True:
        print("\n--- GESTIÓN DE INVENTARIO PROFESIONAL ---")
        print("1. Agregar Producto")
        print("2. Eliminar Producto")
        print("3. Actualizar Producto")
        print("4. Mostrar Inventario")
        print("5. Salir")

        opcion = input("\nSeleccione una opción: ").strip()

        if opcion == "1":
            try:
                id_p = input("ID: ").strip()
                nom = input("Nombre: ").strip()
                cant = int(input("Cantidad: "))
                prec = float(input("Precio: "))
                if not id_p or not nom: raise ValueError("Campos obligatorios.")
                sistema.añadir_producto(Producto(id_p, nom, cant, prec))
            except ValueError:
                print("[ERROR] Entrada inválida. Cantidad y Precio deben ser números.")

        elif opcion == "2":
            id_p = input("Ingrese el ID a eliminar: ").strip()
            sistema.eliminar_producto(id_p)

        elif opcion == "3":
            id_p = input("ID del producto a modificar: ").strip()
            try:
                print("(Deje en blanco para no modificar)")
                c_in = input("Nueva cantidad: ").strip()
                p_in = input("Nuevo precio: ").strip()

                cant = int(c_in) if c_in else None
                prec = float(p_in) if p_in else None

                sistema.actualizar_producto(id_p, cant, prec)
            except ValueError:
                print("[ERROR] Los valores deben ser numéricos.")

        elif opcion == "4":
            sistema.mostrar_inventario()

        elif opcion == "5":
            print("Saliendo del sistema... Datos guardados correctamente.")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    menu()