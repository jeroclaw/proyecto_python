import sqlite3
"""
Conecta a una base de datos SQLite y crea una tabla si no existe

Parameters
----------
db : str
    Path de la base de datos a conectar

Returns
-------
sqlite3.Connection
    Conexion a la base de datos

Raises
------
sqlite3.Error
    Error al intentar conectar a la base de datos
"""
def conexion_bd(db):
    conexion = None

    try:
        conexion = sqlite3.connect(db)
        print(f"Conexion exitosa a {db}")
    except sqlite3.Error as e:
        print(f"Error al intentar conectar {e}")
    crear_tabla(conexion)
    return conexion

"""
Intenta crear una tabla en la base de datos
con la sentencia SQL contenida en el archivo
"create_table.sql". Si la tabla ya existe, no
se hace nada.

Parameters
----------
conexion : sqlite3.Connection
    Conexion a la base de datos

Raises
------
sqlite3.Error
    Error al intentar crear la tabla
"""
def crear_tabla(conexion):
    try:
        with open("create_table.sql", "r") as f:
            sql = f.read()
        cursor = conexion.cursor()
        cursor.execute(sql)
    except sqlite3.Error as e:
        print(f"Error al intentar crear la tabla {e}")

"""
Intenta insertar un registro en la base de datos.

Parameters
----------
conexion : sqlite3.Connection
    Conexion a la base de datos
nombre : str
    Nombre del producto
descripcion : str
    Descripcion del producto
cantidad : int
    Cantidad del producto
precio : float
    Precio del producto
categoria : str
    Categoria del producto
fecha_hora_alta : str
    Fecha y hora de alta del producto en formato "%Y-%m-%d %H:%M:%S.%f"

Returns
-------
int
    Id del registro insertado

Raises
------
sqlite3.Error
    Error al intentar insertar el registro
"""
def insertar_dato(conexion, nombre, descripcion, cantidad, precio, categoria, fecha_hora_alta):
    try:
        cantidad = int(cantidad)
        precio = float(precio)
        dato = (nombre, descripcion, cantidad, precio, categoria, fecha_hora_alta)
        cursor = conexion.cursor()
        cursor.execute("INSERT INTO registro (nombre, descripcion, cantidad, precio, categoria, date_created) VALUES (?, ?, ?, ?, ?, ?)", dato)
        conexion.commit()
        return cursor.lastrowid
    except sqlite3.Error as e :
        print(f"Error al ingresar el registro {e}")

"""
Consulta la cantidad de registros en la tabla registro.

Parameters
----------
conexion : sqlite3.Connection
    Conexion a la base de datos

Returns
-------
int
    Cantidad de registros en la tabla registro

Raises
------
sqlite3.Error
    Error al intentar hacer la consulta
"""
def consultar_cantidad(conexion):
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT COUNT(*) FROM registro")
        return cursor.fetchone()[0]
    except sqlite3.Error as e :
        print(f"Error al hacer la consulta {e}")

"""
Muestra todos los productos registrados en la base de datos.

Parameters
----------
conexion : sqlite3.Connection
    Conexion a la base de datos

Returns
-------
list
    Lista de productos registrados

Raises
------
sqlite3.Error
    Error al intentar hacer la consulta
"""
def mostrar_dato(conexion):
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM registro")
        return cursor.fetchall()
    except sqlite3.Error as e :
        print(f"Error al hacer la consulta {e}")

"""
Muestra todos los productos registrados en la base de datos, con su ID y nombre.

Parameters
----------
conexion : sqlite3.Connection
    Conexion a la base de datos

Returns
-------
list
    Lista de productos registrados con su ID y nombre

Raises
------
sqlite3.Error
    Error al intentar hacer la consulta
"""
def mostrar_dato_nombre(conexion):
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT id, nombre FROM registro")
        return cursor.fetchall()
    except sqlite3.Error as e :
        print(f"Error al hacer la consulta {e}")

"""
Devuelve una lista con los nombres de las columnas de la tabla registro

Parameters
----------
conexion : sqlite3.Connection
    Conexion a la base de datos

Returns
-------
list
    Lista de nombres de columnas de la tabla registro

Raises
------
sqlite3.Error
    Error al intentar hacer la consulta
"""
def obtener_nombre_columnas(conexion):
    cursor = conexion.cursor()
    cursor.execute("PRAGMA table_info(registro)")
    columnas = [columna[1] for columna in cursor.fetchall()]
    return columnas

"""
Actualiza un registro en la base de datos

Parameters
----------
conexion : sqlite3.Connection
    Conexion a la base de datos
id_item : int
    Id del registro a actualizar
columna : str
    Nombre de la columna a actualizar
nuevo_valor : str
    Nuevo valor para la columna
fecha_actualizacion : str
    Fecha y hora de actualizacion del registro en formato "%Y-%m-%d %H:%M:%S.%f"

Raises
------
sqlite3.Error
    Error al intentar actualizar el registro
"""
def actualizar_dato(conexion, id_producto, columna, nuevo_valor, fecha_actualizacion):
    try:
        print(f"Actualizando el registro {id_producto} con la columna {columna} y el nuevo valor {nuevo_valor}")
        cursor = conexion.cursor()
        cursor.execute(f"UPDATE registro SET {columna} = ?, date_updated = ? WHERE id = ?", (nuevo_valor, fecha_actualizacion, id_producto))
        conexion.commit()
    except sqlite3.Error as e :
        print(f"Error al actualizar el registro {e}")

"""
Busca el nombre de un registro por su id.

Parameters
----------
conexion : sqlite3.Connection
    Conexion a la base de datos
id_item : int
    Id del registro a buscar

Returns
-------
str
    Nombre del registro, o None si no se encontró

Raises
------
sqlite3.Error
    Error al intentar hacer la consulta
"""
def buscar_nombre(conexion, id_producto):
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT nombre FROM registro WHERE id = ?", (id_producto))
        resultado = cursor.fetchone()
        if resultado:
            return resultado[0]
        else:
            return None
    except sqlite3.Error as e :
        print(f"Error al hacer la consulta {e}")

"""
Elimina un registro de la base de datos.

Parameters
----------
conexion : sqlite3.Connection
    Conexion a la base de datos
id_item : int
    Id del registro a eliminar

Raises
------
sqlite3.Error
    Error al intentar eliminar el registro
"""
def eliminar_dato(conexion, id_producto):
    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM registro WHERE id = ?", (id_producto,))
        conexion.commit()
    except sqlite3.Error as e :
        print(f"Error al eliminar el registro {e}")

"""
Busca un registro en la base de datos por un campo y valor

Parameters
----------
conexion : sqlite3.Connection
    Conexion a la base de datos
campo : str
    Campo por el que se va a buscar (nombre, descripcion, etc.)
valor : str
    Valor a buscar en el campo

Returns
-------
list
    Lista de registros que coinciden con el valor en el campo

Raises
------
sqlite3.Error
    Error al intentar hacer la consulta
"""
def buscar_dato(conexion, campo, valor):
    try:
        valor_formateado = f"%{valor}%"
        cursor = conexion.cursor()
        cursor.execute(f"SELECT * FROM registro WHERE {campo} LIKE ?", (valor_formateado,))
        return cursor.fetchall()
    except sqlite3.Error as e :
        print(f"Error al hacer la consulta {e}")

"""
Busca un registro en la base de datos por su ID.

Parameters
----------
conexion : sqlite3.Connection
    Conexion a la base de datos
valor : int
    ID del registro a buscar

Returns
-------
list
    Lista de registros que coinciden con el valor en el campo

Raises
------
sqlite3.Error
    Error al intentar hacer la consulta
"""
def buscar_id(conexion, valor):
    try:
        cursor = conexion.cursor()
        cursor.execute(f"SELECT * FROM registro WHERE id = ?", (valor))
        return cursor.fetchall()
    except sqlite3.Error as e :
        print(f"Error al hacer la consulta {e}")

"""
Genera un reporte con los productos que tienen una cantidad igual o menor a la cantidad ingresada por el usuario.

Parameters
----------
conexion : sqlite3.Connection
    Conexion a la base de datos
cantidad : int
    Cantidad maxima de productos a reportar

Returns
-------
list
    Lista de productos que coinciden con la cantidad o menor

Raises
------
sqlite3.Error
    Error al intentar hacer la consulta
"""
def reporte_dato(conexion, cantidad):
    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT id, nombre, cantidad FROM registro WHERE cantidad <= ?", (cantidad,))
        return cursor.fetchall()
    except sqlite3.Error as e :
        print(f"Error al hacer la consulta {e}")