from conexion import conexion_bd, insertar_dato, mostrar_dato, obtener_nombre_columnas, actualizar_dato, buscar_nombre, eliminar_dato, consultar_cantidad, buscar_dato, buscar_id, reporte_dato
from colorama import Fore, Back, init
from datetime import datetime
import re
usuario = input(Fore.GREEN + "Ingrese su nombre de usuario: ") # Solicitar nombre de usuario al iniciar el programa
menu = ["1. Ingresar Registro", "2. Visualizar Registros", "3. Actualizar Registro", "4. Eliminar Registro", "5. Buscar Registro Especifico", "6. Reporte de Productos", "7. Salir"] # Menú de opciones
con = conexion_bd('productos.db')
"""
Inicia el programa y muestra el menú de opciones

Se imprime una bienvenida con el nombre de usuario y se
muestra el menú de opciones. Luego, se entra en un
bucle en el que se procesa la elección del usuario y
se llama a la función correspondiente.

Si se produce un error inesperado, se imprime un
mensaje de error con el detalle del error.
"""
def iniciar_programa():
    try:
        print(Fore.BLUE + Back.WHITE + f"Bienvenido, {usuario}!" + Back.RESET)
        while True:
            print(Fore.GREEN + "\nMenú de opciones:")
            for opcion in menu:
                print(Fore.WHITE + Back.GREEN + opcion + Back.RESET)
            eleccion = input(Fore.GREEN + "Seleccione una opción (1-7): ")
            match eleccion:
                case "1":
                    agregar_producto()
                case "2":
                    mostrar_productos()
                case "3":            
                    actualizar_producto()
                case "4":
                    eliminar_producto()
                case "5":            
                    buscar_producto()
                case "6":            
                    reporte_producto()
                case "7":
                    print("Saliendo del programa. ¡Hasta luego!")
                    break
                case _:
                    print("Opción no válida. Por favor, intente de nuevo.")
    except Exception as e:
        print(Fore.RED + Back.WHITE + f"Error inesperado: {e}" + Back.RESET)
        

"""
Agrega un producto a la base de datos.

Se solicita al usuario que ingrese el nombre, descripción, categoría, cantidad y precio del producto.
Luego, se verifica que la información ingresada cumpla con los requisitos mínimos (nombre y categoría no numéricos, cantidad y precio positivos, descripción no vacía).

Si se produce un error inesperado, se imprime un mensaje de error con el detalle del error.
"""
def agregar_producto():
    try:
        nombre      = input(Fore.GREEN + "Ingrese el nombre del producto: ")
        descripcion = input(Fore.GREEN + "Ingrese una descripcion del producto: ")
        categoria   = input(Fore.GREEN + "Ingrese la categoría del producto: ")
        cantidad    = input(Fore.GREEN + "Ingrese la cantidad del producto: ")
        precio      = input(Fore.GREEN + "Ingrese el precio del producto: ")
        if not re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúÑñ ]+", nombre):
            raise ValueError("El nombre del producto debe ser un texto no numérico.")
        if not re.fullmatch(r"[A-Za-zÁÉÍÓÚáéíóúÑñ ]+", categoria):
            raise ValueError("La categoría del producto debe ser un texto no numérico.")
        if descripcion.strip() == "":
            raise ValueError("La descripción del producto debe tener algun un texto")
        if not cantidad.isdigit() or int(cantidad) <= 0:
            raise ValueError("La cantidad del producto debe ser un número positivo.")
        if not precio.isdigit() or int(precio) <= 0:
            raise ValueError("El precio del producto debe ser un número positivo.")

        fecha_hora_alta = datetime.now()
        id = insertar_dato(con, nombre, descripcion, cantidad, precio, categoria, fecha_hora_alta)
        print(Fore.BLUE + Back.WHITE + f"Producto '{id}' - '{nombre}' agregado exitosamente." + Back.RESET)
    except ValueError as e:
        print(Fore.RED + Back.WHITE + f"Error: {e}" + Back.RESET)
    except Exception as e:
        print(Fore.RED + Back.WHITE + f"Error inesperado: {e}" + Back.RESET)

"""
Muestra todos los productos registrados en la base de datos.

Se muestra una tabla con todos los productos, incluyendo el
nombre, descripción, cantidad, precio, categoría, fecha
de alta y fecha de modificación, si corresponde.

Si no hay productos registrados, se muestra un mensaje de error.
"""
def mostrar_productos():
    try:
        consutar_cantidad = consultar_cantidad(con)
        if consutar_cantidad == 0:
            raise ValueError("No hay productos registrados.") 
        productos = mostrar_dato(con)
        print(Fore.BLUE + Back.WHITE + "Productos:\n" + Back.RESET)
        print(Fore.WHITE + Back.BLUE + "Indice | Nombre | Descripción | Cantidad | Precio | Categoría | Fecha Alta | Fecha Modificación" + Back.RESET)
        for idx, producto in enumerate(productos):
            fecha_hora_texto = producto[6]
            fecha_hora_objeto  = datetime.strptime(fecha_hora_texto, "%Y-%m-%d %H:%M:%S.%f")
            fecha_hora_formateada = fecha_hora_objeto.strftime("%d/%m/%Y %H:%M")
            if producto[7] is not None:
                fecha_modificacion_texto = producto[7]
                fecha_modificacion_objeto  = datetime.strptime(fecha_modificacion_texto, "%Y-%m-%d %H:%M:%S.%f")
                fecha_modificacion_formateada = fecha_modificacion_objeto.strftime("%d/%m/%Y %H:%M")
            else:
                fecha_modificacion_formateada = "No modificado"
            print(Fore.WHITE + Back.BLUE + f"{producto[0]} | {producto[1]} | {producto[2]} | {producto[3]} | {producto[4]} | {producto[5]} | {fecha_hora_formateada} | {fecha_modificacion_formateada}" + Back.RESET)
    except ValueError as e:
        print(Fore.RED + Back.WHITE + f"Error: {e}" + Back.RESET)
    except Exception as e:
        print(Fore.RED + Back.WHITE + f"Error inesperado: {e}" + Back.RESET)

"""
Actualiza un producto en la base de datos.

Se solicita al usuario que ingrese el ID del producto a actualizar, 
la columna a actualizar y el nuevo valor para esa columna.

Si se produce un error inesperado, se imprime un mensaje de error con el detalle del error.
"""
def actualizar_producto():
    try:
        consutar_cantidad = consultar_cantidad(con)
        if consutar_cantidad == 0:
            raise ValueError("No hay productos registrados.")   
        mostrar_productos()
        id_producto = input(Fore.GREEN + "Ingrese el ID del producto a actualizar: ")
        columnas = obtener_nombre_columnas(con)
        print(Fore.BLUE + Back.WHITE + "Columnas disponibles:" + Back.RESET)
        for columna in columnas:
            print(Fore.WHITE + Back.BLUE + f"{columna}" + Back.RESET)
        opcion = input(Fore.GREEN + "Ingrese el nombre de la columna a actualizar: ").upper()
        if opcion not in [columna.upper() for columna in columnas]:
            print(Fore.RED + Back.WHITE + "Opción no válida. Por favor, intente de nuevo." + Back.RESET)
            return
        nuevo_valor = input(Fore.GREEN + f"Ingrese el nuevo valor para el campo '{opcion}': ")
        fecha_actualizacion = datetime.now()
        actualizar_dato(con, id_producto, opcion, nuevo_valor,fecha_actualizacion)
        print(Fore.WHITE + Back.BLUE + f"Producto id '{id_producto}' modificado exitosamente." + Back.RESET)
    except ValueError as e:
        print(Fore.RED + Back.WHITE + f"Error: {e}" + Back.RESET)
    except Exception as e:  
        print(Fore.RED + Back.WHITE + f"Error inesperado: {e}" + Back.RESET)

"""
Elimina un producto de la base de datos.

Se solicita al usuario que ingrese el ID del producto a eliminar, y se
pide confirmación antes de eliminar el producto.

Si se produce un error inesperado, se imprime un mensaje de error con el detalle del error.
"""
def eliminar_producto():
    try:
        consutar_cantidad = consultar_cantidad(con)
        if consutar_cantidad == 0:
            raise ValueError("No hay productos registrados.") 
        mostrar_productos()
        id_eliminar = input(Fore.GREEN + "Ingrese el id del producto a eliminar: ")
        nombre = buscar_nombre(con, id_eliminar)
        if nombre is None:
            raise ValueError("ID ingresado es invalido")
        confirmacion = input(Fore.GREEN + f"Estas seguro que deseas elimminar el producto {nombre} ? (s/n): ").strip().lower()
        if confirmacion == "s":
            eliminar_dato(con, id_eliminar)
            print(Fore.WHITE + Back.BLUE + f"Producto '{id_eliminar}' eliminado exitosamente." + Back.RESET)
        else:
            print( Fore.WHITE + Back.BLUE + "Operación cancelada." + Back.RESET)
    except ValueError as e:
        print(Fore.RED + Back.WHITE + f"Error: {e}" + Back.RESET)
    except Exception as e:
        print(Fore.RED + Back.WHITE + f"Error inesperado: {e}" + Back.RESET)
    

"""
Busca un producto por nombre, id o categoría.

Se solicita al usuario que ingrese el tipo de búsqueda (id, nombre o categoría) y el valor a buscar.
Luego, se muestra el producto encontrado.

Si se produce un error inesperado, se imprime un mensaje de error con el detalle del error.
"""
def buscar_producto():
    try:
        consutar_cantidad = consultar_cantidad(con)
        if consutar_cantidad == 0:
            raise ValueError("No hay productos registrados.")
        menu_busqueda = ["1. Id", "2. Nombre", "3. Categoria"] # Menú busqueda
        print(Fore.BLUE + Back.WHITE + "Menú de opciones a buscar:" + Back.RESET)
        for opcion in menu_busqueda:
            print(Fore.WHITE + Back.BLUE + opcion + Back.RESET)
        eleccion = input(Fore.GREEN + "Seleccione una opcion a buscar(1-3): ")
        match eleccion:
            case "1":
                campo= "id"
                dato = input(Fore.GREEN + "Ingrese el id del producto a buscar: ")
                if not dato.isdigit() or int(dato) <= 0:
                    raise ValueError("El id debe ser un número positivo.")
                
            case "2":
                campo= "nombre"
                dato = input(Fore.GREEN + "Ingrese el nombre del producto a buscar: ")
                if not dato.isalpha():
                    raise ValueError("El nombre del producto debe ser un texto no numérico.")
            case "3":
                campo= "categoria"
                dato = input(Fore.GREEN + "Ingrese la categoría del producto a buscar: ")
                if not dato.isalpha():
                    raise ValueError("La categoría del producto debe ser un texto no numérico.")
            case _:
                print(Fore.RED + Back.WHITE + "Opción no válida. Por favor, intente de nuevo." + Back.RESET)
                return
            
        if eleccion == "1":
            productos = buscar_id(con, dato)
        else:
            productos = buscar_dato(con, campo, str(dato))

        if not productos:
            raise ValueError("Producto no encontrado.")
        print(Fore.BLUE + Back.WHITE + "Productos:\n" + Back.RESET)
        print(Fore.WHITE + Back.BLUE + "Indice | Nombre | Descripción | Cantidad | Precio | Categoría | Fecha Alta | Fecha Modificación" + Back.RESET)
        for idx, producto in enumerate(productos):
            fecha_hora_texto = producto[6]
            fecha_hora_objeto  = datetime.strptime(fecha_hora_texto, "%Y-%m-%d %H:%M:%S.%f")
            fecha_hora_formateada = fecha_hora_objeto.strftime("%d/%m/%Y %H:%M")
            if producto[7] is not None:
                fecha_modificacion_texto = producto[7]
                fecha_modificacion_objeto  = datetime.strptime(fecha_modificacion_texto, "%Y-%m-%d %H:%M:%S.%f")
                fecha_modificacion_formateada = fecha_modificacion_objeto.strftime("%d/%m/%Y %H:%M")
            else:
                fecha_modificacion_formateada = "No modificado"
            print(Fore.WHITE + Back.BLUE + f"{producto[0]} | {producto[1]} | {producto[2]} | {producto[3]} | {producto[4]} | {producto[5]} | {fecha_hora_formateada} | {fecha_modificacion_formateada}" + Back.RESET)
        
    except ValueError as e:
        print(Fore.RED + Back.WHITE + f"Error: {e}" + Back.RESET)
    except Exception as e:
        print(Fore.RED + Back.WHITE + f"Error inesperado: {e}" + Back.RESET)

"""
Genera un reporte con los productos que tienen una cantidad igual o menor a la cantidad ingresada por el usuario.

Se solicita al usuario que ingrese la cantidad minima de productos que se desean reportar.
Luego, se muestra un reporte con los productos que cumplan con esa cantidad o menor.

Si no se encuentran productos con esa cantidad o menor, se muestra un mensaje de error.
Si se produce un error inesperado, se muestra un mensaje de error con el detalle del error.
"""
def reporte_producto():
    try:
        consutar_cantidad = consultar_cantidad(con)
        if consutar_cantidad == 0:
            raise ValueError("No hay productos registrados.")
        cantidad = input(Fore.GREEN + "Ingresa el valor maximo de cantidad que contiene los productos: ")
        productos_repo = reporte_dato(con, cantidad)
        if not productos_repo:
            raise ValueError("No se encontraron productos con esa cantidad o menor")
        print(Fore.BLUE + Back.WHITE + "Reporte Cantidad:\n" + Back.RESET)
        print(Fore.WHITE + Back.BLUE + "Indice | Nombre | Cantidad" + Back.RESET)
        for idx, producto in enumerate(productos_repo):
            print(Fore.WHITE + Back.BLUE + f"{producto[0]} | {producto[1]} | {producto[2]} " + Back.RESET)
    except ValueError as e:
        print(Fore.RED + Back.WHITE + f"Error: {e}" + Back.RESET)
    except Exception as e:
        print(Fore.RED + Back.WHITE + f"Error inesperado: {e}" + Back.RESET)


iniciar_programa()

