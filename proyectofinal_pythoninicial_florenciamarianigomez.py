import sqlite3
from colorama import init, Fore

init(autoreset=True)  # Hace que el color se reinicie solo después de cada print


def crear_tabla():  # Crea la base de datos y la tabla productos si no existen
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT
        )
    """)
    conexion.commit()
    conexion.close()


def registrar_producto():  # Pide los datos y agrega un producto nuevo
    try:
        nombre = input("Nombre: ").strip()
        if nombre == "":
            print("El nombre no puede estar vacío.")
            return
        descripcion = input("Descripción: ").strip()
        cantidad = int(input("Cantidad: "))
        precio = float(input("Precio: "))
        categoria = input("Categoría: ").strip()

        conexion = sqlite3.connect("inventario.db")
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria) VALUES (?, ?, ?, ?, ?)",
            (nombre, descripcion, cantidad, precio, categoria),
        )
        conexion.commit()
        conexion.close()
        print("Producto registrado correctamente.")
    except ValueError:
        print("Cantidad y precio deben ser números válidos.")


def mostrar_productos():  # Muestra todos los productos registrados
    conexion = sqlite3.connect("inventario.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM productos")
    productos = cursor.fetchall()
    conexion.close()

    if productos:
        for p in productos:
            print(f"ID: {p[0]} | {p[1]} | {p[2]} | Cantidad: {p[3]} | Precio: ${p[4]} | Categoría: {p[5]}")
    else:
        print("No hay productos registrados.")


def actualizar_producto():  # Modifica los datos de un producto según su ID
    try:
        id_producto = int(input("ID del producto a actualizar: "))
        nombre = input("Nuevo nombre: ").strip()
        if nombre == "":
            print("El nombre no puede estar vacío.")
            return
        descripcion = input("Nueva descripción: ").strip()
        cantidad = int(input("Nueva cantidad: "))
        precio = float(input("Nuevo precio: "))
        categoria = input("Nueva categoría: ").strip()

        conexion = sqlite3.connect("inventario.db")
        cursor = conexion.cursor()
        cursor.execute(
            "UPDATE productos SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ? WHERE id = ?",
            (nombre, descripcion, cantidad, precio, categoria, id_producto),
        )
        if cursor.rowcount > 0:
            conexion.commit()
            print("Producto actualizado correctamente.")
        else:
            print("No se encontró ningún producto con ese ID.")
        conexion.close()
    except ValueError:
        print("Ingresá valores numéricos válidos.")


def eliminar_producto():  # Elimina un producto según su ID, con confirmación
    try:
        id_producto = int(input("ID del producto a eliminar: "))
        confirmar = input(f"¿Seguro que querés eliminar el producto {id_producto}? (s/n): ").strip().lower()

        if confirmar == "s":
            conexion = sqlite3.connect("inventario.db")
            cursor = conexion.cursor()
            cursor.execute("DELETE FROM productos WHERE id = ?", (id_producto,))
            if cursor.rowcount > 0:
                conexion.commit()
                print("Producto eliminado correctamente.")
            else:
                print("No se encontró ningún producto con ese ID.")
            conexion.close()
        else:
            print("Operación cancelada.")
    except ValueError:
        print("El ID debe ser un número.")


def buscar_producto():  # Busca y muestra un producto según su ID
    try:
        id_producto = int(input("ID del producto a buscar: "))

        conexion = sqlite3.connect("inventario.db")
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos WHERE id = ?", (id_producto,))
        p = cursor.fetchone()
        conexion.close()

        if p:
            print(f"ID: {p[0]} | {p[1]} | {p[2]} | Cantidad: {p[3]} | Precio: ${p[4]} | Categoría: {p[5]}")
        else:
            print("No se encontró ningún producto con ese ID.")
    except ValueError:
        print("El ID debe ser un número.")


def reporte_stock_bajo():  # Lista los productos con cantidad igual o inferior a un límite
    try:
        limite = int(input("Mostrar productos con cantidad igual o menor a: "))

        conexion = sqlite3.connect("inventario.db")
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM productos WHERE cantidad <= ?", (limite,))
        productos = cursor.fetchall()
        conexion.close()

        if productos:
            for p in productos:
                print(f"ID: {p[0]} | {p[1]} | Cantidad: {p[3]}")
        else:
            print("No hay productos con esa cantidad o menos.")
    except ValueError:
        print("El límite debe ser un número.")


def menu():  # Menú principal que permite acceder a cada funcionalidad
    crear_tabla()
    while True:
        print(Fore.MAGENTA + "\n❀❀❀ INVENTARIO ❀❀❀")
        print("1. Registrar producto")
        print("2. Mostrar productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Buscar producto por ID")
        print("6. Reporte de stock bajo")
        print(Fore.BLUE + "7. Salir")

        opcion = input("Elegí una opción: ").strip()

        if opcion == "1":
            registrar_producto()
        elif opcion == "2":
            mostrar_productos()
        elif opcion == "3":
            actualizar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            buscar_producto()
        elif opcion == "6":
            reporte_stock_bajo()
        elif opcion == "7":
            print(Fore.CYAN + "Hasta luego ⟡")
            break
        else:
            print(Fore.RED + "Opción inválida.")


menu()
