import os

# --- CLASE PRODUCTO ---
class Producto:
    def __init__(self, id_p, nombre, cantidad, precio):
        self.id_p = id_p
        self.nombre = nombre
        self.cantidad = int(cantidad)
        self.precio = float(precio)

    def __str__(self):
        # Formato para guardar en el archivo TXT
        return f"{self.id_p},{self.nombre},{self.cantidad},{self.precio}"

# --- CLASE INVENTARIO ---
class Inventario:
    def __init__(self, archivo="inventario.txt"):
        self.archivo = archivo
        self.productos = {}
        self.cargar_desde_archivo()

    def cargar_desde_archivo(self):
        """Carga automática al iniciar el programa"""
        try:
            if not os.path.exists(self.archivo):
                # Crea el archivo si no existe (Requisito de la tarea)
                with open(self.archivo, 'w', encoding='utf-8') as f: pass
                return
            with open(self.archivo, 'r', encoding='utf-8') as f:
                for linea in f:
                    partes = linea.strip().split(',')
                    if len(partes) == 4:
                        p = Producto(*partes)
                        self.productos[p.id_p] = p
            print(">>> Sistema: Datos cargados correctamente.")
        except Exception as e:
            print(f">>> Error al cargar archivo: {e}")

    def guardar(self):
        """Escribe los cambios en el archivo TXT"""
        try:
            with open(self.archivo, 'w', encoding='utf-8') as f:
                for p in self.productos.values():
                    f.write(str(p) + "\n")
        except PermissionError:
            print(">>> Error: No hay permisos para escribir en el archivo.")

    def agregar(self, p):
        if p.id_p in self.productos:
            print(">>> Error: El ID ya existe.")
        else:
            self.productos[p.id_p] = p
            self.guardar()
            print(f">>> Éxito: '{p.nombre}' añadido y guardado.")

    def eliminar(self, id_p):
        if id_p in self.productos:
            del self.productos[id_p]
            self.guardar()
            print(f">>> Éxito: Producto {id_p} eliminado.")
        else:
            print(">>> Error: ID no encontrado.")

    def actualizar(self, id_p, cant, pre):
        if id_p in self.productos:
            try:
                self.productos[id_p].cantidad = int(cant)
                self.productos[id_p].precio = float(pre)
                self.guardar()
                print(f">>> Éxito: Producto {id_p} actualizado.")
            except ValueError:
                print(">>> Error: Cantidad y precio deben ser numéricos.")
        else:
            print(">>> Error: ID no encontrado.")

# --- INTERFAZ DE USUARIO ---
def ejecutar_menu():
    inv = Inventario()
    while True:
        print("\n=== SISTEMA DE GESTIÓN DE INVENTARIO V2 ===")
        print("1. Agregar | 2. Eliminar | 3. Actualizar | 4. Mostrar | 5. Salir")
        op = input("Seleccione una opción: ")

        if op == "1":
            try:
                i = input("ID: "); n = input("Nombre: ")
                c = input("Cantidad: "); p = input("Precio: ")
                inv.agregar(Producto(i, n, c, p))
            except ValueError:
                print(">>> Error: Datos numéricos inválidos.")
        elif op == "2":
            inv.eliminar(input("ID a eliminar: "))
        elif op == "3":
            i = input("ID: "); c = input("Nueva cantidad: "); p = input("Nuevo precio: ")
            inv.actualizar(i, c, p)
        elif op == "4":
            print("\n--- LISTADO ACTUAL EN ARCHIVO ---")
            if not inv.productos:
                print("Inventario vacío.")
            for p in inv.productos.values():
                print(f"ID: {p.id_p} | {p.nombre} | Stock: {p.cantidad} | $: {p.precio}")
        elif op == "5":
            print("Saliendo del sistema...")
            break

if __name__ == "__main__":
    ejecutar_menu()