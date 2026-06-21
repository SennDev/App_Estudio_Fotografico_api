# App Estudio Fotográfico API

Backend inicial para una aplicación móvil web/híbrida de venta de productos y servicios de un estudio fotográfico. Este proyecto usa una API sencilla con FastAPI y una base de datos MariaDB/MySQL local desde XAMPP.

## Tecnologías utilizadas

- Python
- FastAPI
- SQLAlchemy
- Pydantic
- PyMySQL
- MariaDB/MySQL con XAMPP
- Uvicorn

## Requisitos

- Python instalado.
- XAMPP instalado.
- MySQL/MariaDB activo desde el panel de XAMPP.
- phpMyAdmin para crear la base de datos.

## Preparar la base de datos

1. Abrir el panel de XAMPP.
2. Iniciar el servicio **MySQL**.
3. Abrir phpMyAdmin desde XAMPP o entrar a `http://localhost/phpmyadmin`.
4. Crear una base de datos llamada:

```sql
foto_estudio_db
```

No es necesario crear las tablas manualmente. La API las crea automáticamente al iniciar usando SQLAlchemy:

```python
Base.metadata.create_all(bind=engine)
```

## Crear entorno virtual

Desde la carpeta del backend:

```bash
cd App_Estudio_Fotografico_api
python -m venv .venv
```

Activar el entorno virtual en Windows:

```bash
.venv\Scripts\activate
```

## Instalar dependencias

```bash
pip install -r requirements.txt
```

## Configurar variables de entorno

Crear el archivo `.env` copiando el ejemplo:

```bash
copy .env.example .env
```

Configuración esperada para XAMPP:

```env
DB_HOST=localhost
DB_PORT=3307
DB_USER=root
DB_PASSWORD=
DB_NAME=foto_estudio_db
```

El archivo `.env` está incluido en `.gitignore` para evitar subir configuraciones locales.

## Ejecutar el servidor

Desde la carpeta `App_Estudio_Fotografico_api`:

```bash
uvicorn app.main:app --reload
```

La API quedará disponible en:

- `http://localhost:8000`
- Swagger: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Datos iniciales

Al iniciar la API se ejecuta un seed que inserta categorías y productos iniciales solo si no existen. Esto permite probar el backend inmediatamente desde Swagger o Postman.

Categorías iniciales:

- Sesiones fotográficas
- Impresiones
- Álbumes
- Marcos
- Servicios digitales

## Endpoints principales

### Health check

```http
GET /
```

Respuesta esperada:

```json
{
  "message": "API de App Estudio Fotográfico funcionando correctamente"
}
```

### Categorías

```http
GET /api/categorias
GET /api/categorias/{categoria_id}
POST /api/categorias
PUT /api/categorias/{categoria_id}
DELETE /api/categorias/{categoria_id}
```

El borrado de categorías es lógico: la categoría queda con `activa = false`.

### Productos

```http
GET /api/productos
GET /api/productos?incluir_inactivos=true
GET /api/productos?categoria_id=1
GET /api/productos/{producto_id}
POST /api/productos
PUT /api/productos/{producto_id}
DELETE /api/productos/{producto_id}
```

El borrado de productos es lógico: el producto queda con `activo = false`.

### Pedidos

```http
GET /api/pedidos
GET /api/pedidos/{pedido_id}
POST /api/pedidos
PUT /api/pedidos/{pedido_id}/estado
```

Al crear un pedido, el backend calcula automáticamente:

```text
total_estimado = producto.precio * cantidad
```

El cliente no debe enviar `total_estimado`.

Estados permitidos para pedidos:

- pendiente
- confirmado
- cancelado
- entregado

## Ejemplo para crear un producto

```json
{
  "nombre": "Sesión infantil",
  "descripcion": "Sesión fotográfica para niños en estudio.",
  "precio": 850,
  "stock": 10,
  "imagen_url": "assets/img/productos/sesion-infantil.jpg",
  "categoria_id": 1
}
```

## Ejemplo para crear un pedido

```json
{
  "nombre_cliente": "Ana López",
  "telefono_cliente": "5551234567",
  "correo_cliente": "ana@example.com",
  "producto_id": 1,
  "cantidad": 2,
  "fecha_evento": "2026-07-10",
  "observaciones": "Entregar fotos en formato digital."
}
```

## Conexión futura con Angular 20

El frontend Angular mobile-first se conectará a esta API usando peticiones HTTP. Durante desarrollo, Angular normalmente se ejecuta en:

```text
http://localhost:4200
```

Por eso el backend ya incluye CORS para permitir ese origen.

## Notas para Cordova y Android

Cuando la app Angular se compile y se copie a Cordova, el acceso al backend dependerá del entorno:

- En el navegador del equipo: usar `http://localhost:8000`.
- En el emulador de Android: usar `http://10.0.2.2:8000` para acceder al backend del equipo host.
- En un dispositivo Android físico: usar la IP local de la computadora donde corre FastAPI, por ejemplo `http://192.168.1.50:8000`.

Para pruebas desde otros dispositivos puede ser necesario iniciar Uvicorn con:

```bash
uvicorn app.main:app --reload --host 0.0.0.0
```

## Alcance actual

Este backend incluye:

- CRUD básico de categorías.
- CRUD básico de productos.
- Borrado lógico de categorías y productos.
- Creación y consulta de pedidos.
- Actualización de estado de pedidos.
- Carga inicial de datos.
- Configuración con `.env`.
- CORS para futura integración con Angular y Cordova.

No incluye autenticación, pagos, carrito de compras, subida real de imágenes, Angular, Cordova ni archivos de Android Studio.
