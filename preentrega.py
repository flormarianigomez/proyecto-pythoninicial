productos = []

while True:
    print()
    print("Sistema de gestión de productos")
    print()
    print("1. Agregar producto")
    print("2. Mostrar productos")
    print("3. Buscar producto")
    print("4. Eliminar producto")
    print("5. Salir")
    print()

    opcion = input("Elegí una opción: ")

    if opcion == "1":
        nombre = input("Nombre del producto: ")
        if nombre == "":
            print("El nombre no puede estar vacío.")
            continue

        categoria = input("Categoría del producto: ")
        if categoria == "":
            print("La categoría no puede estar vacía.")
            continue

        precio = input("Precio (sin centavos): ")
        if not precio.isdigit():
            print("El precio tiene que ser un número entero, sin centavos.")
            continue

        precio = int(precio)
        producto = [nombre, categoria, precio]
        productos.append(producto)
        print("Producto agregado.")

    elif opcion == "2":
        if len(productos) == 0:
            print("No hay productos cargados.")
        else:
            print("Productos registrados:")
            numero = 1
            for p in productos:
                print(f"{numero}. Nombre: {p[0]} | Categoría: {p[1]} | Precio: ${p[2]}")
                numero += 1

    elif opcion == "3":
        busqueda = input("Nombre a buscar: ")
        if busqueda == "":
            print("Tenés que escribir un nombre.")
            continue

        encontrados = 0
        for p in productos:
            if busqueda.lower() in p[0].lower():
                print(f"Nombre: {p[0]} | Categoría: {p[1]} | Precio: ${p[2]}")
                encontrados += 1

        if encontrados == 0:
            print("No se encontraron resultados.")

    elif opcion == "4":
        if len(productos) == 0:
            print("No hay productos para eliminar.")
            continue

        numero = 1
        for p in productos:
            print(f"{numero}. {p[0]} - {p[1]} - ${p[2]}")
            numero += 1

        posicion = input("Número del producto a eliminar: ")
        if not posicion.isdigit():
            print("Tenés que ingresar un número.")
            continue

        posicion = int(posicion)
        if posicion < 1 or posicion > len(productos):
            print("Ese número no existe en la lista.")
        else:
            eliminado = productos.pop(posicion - 1)
            print(f"Se eliminó el producto {eliminado[0]}.")

    elif opcion == "5":
        print("Muchas gracias por usar nuestro sistema. ¡Hasta pronto!")
        break

    else:
        print("Opción inválida, elegí un número del 1 al 5.")