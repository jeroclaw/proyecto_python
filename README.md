# 📦 Sistema de Gestión de Inventario

Sistema de gestión de productos desarrollado en Python con base de datos SQLite, diseñado para registrar, consultar, actualizar y generar reportes de inventario de manera eficiente.

## 🎯 Descripción

Este proyecto es un **sistema CRUD completo** (Create, Read, Update, Delete) que permite administrar un inventario de productos con las siguientes características:

- ✅ Registro de productos con validación de datos
- 📊 Visualización de inventario completo
- ✏️ Actualización de registros existentes
- 🗑️ Eliminación segura con confirmación
- 🔍 Búsqueda por ID, nombre o categoría
- 📈 Generación de reportes por cantidad
- 🎨 Interfaz colorida en consola
- 📅 Registro automático de fechas de alta y modificación

## 📁 Estructura del Proyecto

```
proyecto/
│
├── juan.roclaw_entrega.py    # Archivo principal (ejecutar este)
├── conexion.py                # Módulo de conexión y operaciones BD
├── create_table.sql           # Script SQL para crear tabla
└── productos.db               # Base de datos SQLite (se crea automáticamente)
```

## 🚀 Instalación

### Prerrequisitos

- Python 3.10 o superior
- pip (gestor de paquetes de Python)

### Dependencias

Instalar las bibliotecas necesarias:

```bash
pip install colorama
```

> **Nota:** `sqlite3` y `datetime` vienen incluidos en Python por defecto.

## ▶️ Ejecución

Para iniciar el sistema, ejecutar:

```bash
python juan.roclaw_entrega.py
```

Al iniciar, se solicitará un nombre de usuario y se mostrará el menú principal.

## 🎮 Funcionalidades

### Menú Principal

```
1. Ingresar Registro
2. Visualizar Registros
3. Actualizar Registro
4. Eliminar Registro
5. Buscar Registro Específico
6. Reporte de Productos
7. Salir
```

### 1️⃣ Ingresar Registro

Permite agregar un nuevo producto al inventario. Solicita:

- **Nombre:** Solo texto (no numérico)
- **Descripción:** Texto descriptivo
- **Categoría:** Solo texto (no numérico)
- **Cantidad:** Número entero positivo
- **Precio:** Número positivo

**Validaciones automáticas:**
- Nombres y categorías sin números
- Descripción no vacía
- Cantidad y precio positivos

### 2️⃣ Visualizar Registros

Muestra todos los productos en formato tabla con:
- ID único
- Nombre y descripción
- Cantidad disponible
- Precio
- Categoría
- Fecha de alta
- Fecha de última modificación

### 3️⃣ Actualizar Registro

Permite modificar cualquier campo de un producto existente:

1. Muestra todos los productos
2. Solicita el ID del producto
3. Muestra las columnas disponibles
4. Actualiza el campo seleccionado
5. Registra automáticamente la fecha de modificación

### 4️⃣ Eliminar Registro

Elimina un producto del inventario con confirmación:

1. Muestra todos los productos
2. Solicita el ID a eliminar
3. Pide confirmación (s/n)
4. Elimina el registro si se confirma

### 5️⃣ Buscar Registro Específico

Búsqueda flexible por tres criterios:

- **Por ID:** Búsqueda exacta por identificador
- **Por Nombre:** Búsqueda parcial (coincidencia aproximada)
- **Por Categoría:** Búsqueda parcial en categorías

Muestra todos los productos que coincidan con el criterio.

### 6️⃣ Reporte de Productos

Genera un reporte de productos con **stock bajo o igual** a un valor especificado.

**Ejemplo:** Si ingresa "10", mostrará todos los productos con cantidad ≤ 10.

Útil para:
- Identificar productos con bajo stock
- Planificar reabastecimiento
- Control de inventario

## 🗄️ Base de Datos

### Tabla: `registro`

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `id` | INTEGER | Clave primaria autoincremental |
| `nombre` | TEXT | Nombre del producto |
| `descripcion` | TEXT | Descripción del producto |
| `cantidad` | INTEGER | Cantidad en stock |
| `precio` | REAL | Precio del producto |
| `categoria` | TEXT | Categoría del producto |
| `date_created` | TEXT | Fecha y hora de creación |
| `date_updated` | TEXT | Fecha y hora de última modificación |

## 📊 Diagrama de Flujo

```mermaid
graph TD
    A[Inicio] --> B[Solicitar Usuario]
    B --> C{Menú Principal}
    C -->|1| D[Ingresar Registro]
    C -->|2| E[Visualizar Registros]
    C -->|3| F[Actualizar Registro]
    C -->|4| G[Eliminar Registro]
    C -->|5| H[Buscar Registro]
    C -->|6| I[Reporte de Productos]
    C -->|7| J[Salir]
    
    D --> K[Validar Datos]
    K --> L[Insertar en BD]
    L --> C
    
    E --> M[Consultar BD]
    M --> N[Mostrar Tabla]
    N --> C
    
    F --> O[Seleccionar ID]
    O --> P[Seleccionar Columna]
    P --> Q[Actualizar BD]
    Q --> C
    
    G --> R[Seleccionar ID]
    R --> S{Confirmar?}
    S -->|Sí| T[Eliminar de BD]
    S -->|No| C
    T --> C
    
    H --> U{Tipo de Búsqueda}
    U -->|ID| V[Buscar por ID]
    U -->|Nombre| W[Buscar por Nombre]
    U -->|Categoría| X[Buscar por Categoría]
    V --> Y[Mostrar Resultados]
    W --> Y
    X --> Y
    Y --> C
    
    I --> Z[Ingresar Cantidad Máxima]
    Z --> AA[Generar Reporte]
    AA --> C
    
    J --> AB[Fin]
```

## 🛠️ Arquitectura del Sistema

### Módulo `conexion.py`

Contiene todas las funciones de interacción con la base de datos:

- `conexion_bd()` - Establece conexión con SQLite
- `crear_tabla()` - Crea la tabla si no existe
- `insertar_dato()` - Inserta nuevos registros
- `consultar_cantidad()` - Cuenta registros totales
- `mostrar_dato()` - Recupera todos los registros
- `mostrar_dato_nombre()` - Lista ID y nombres
- `obtener_nombre_columnas()` - Obtiene columnas de la tabla
- `actualizar_dato()` - Actualiza registros existentes
- `buscar_nombre()` - Busca nombre por ID
- `eliminar_dato()` - Elimina registros
- `buscar_dato()` - Búsqueda por campo y valor
- `buscar_id()` - Búsqueda específica por ID
- `reporte_dato()` - Genera reportes filtrados

### Módulo `juan.roclaw_entrega.py`

Archivo principal que contiene:

- Interfaz de usuario en consola
- Validación de entradas
- Manejo de errores
- Formateo visual con colorama
- Lógica del menú y navegación

## ⚠️ Manejo de Errores

El sistema incluye validación y manejo robusto de errores:

- ✅ Validación de tipos de datos
- ✅ Verificación de valores positivos
- ✅ Protección contra inyección SQL (queries parametrizadas)
- ✅ Confirmación antes de eliminar
- ✅ Mensajes de error descriptivos con colores

## 🎨 Características Visuales

- **Colorama:** Interfaz colorida para mejor UX
  - Verde: Inputs y menús
  - Azul: Información y éxito
  - Rojo: Errores y advertencias
- **Formato de fechas:** dd/mm/yyyy HH:MM
- **Tablas organizadas:** Visualización clara de datos

## 📝 Requisitos del Archivo `create_table.sql`

Debe contener el SQL para crear la tabla `registro`:

```sql
CREATE TABLE IF NOT EXISTS registro (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    descripcion TEXT,
    cantidad INTEGER NOT NULL,
    precio REAL NOT NULL,
    categoria TEXT,
    date_created TEXT NOT NULL,
    date_updated TEXT
);
```

## 🤝 Contribuciones

Este proyecto fue desarrollado como sistema de gestión de inventario educativo. Las contribuciones son bienvenidas.

## 📄 Licencia

Proyecto de código abierto para fines educativos.

## 👤 Autor

**Juan Roclaw**

---

**¿Necesitas ayuda?** Abre un issue en el repositorio o contacta al desarrollador.

⭐ Si te resultó útil, ¡dale una estrella al repositorio!