# RutaSur Fleet & Service API

API RESTful para el complejo logístico y centro de servicios automotrices **RutaSur Fleet & Service**.
Gestiona **clientes**, **categorías de servicio**, **vehículos** y **órdenes de trabajo**, con respuestas
estrictamente en JSON, validaciones de negocio, base de datos relacional MySQL y autenticación mediante
JSON Web Tokens (JWT) con control de acceso por rol.

- Proyecto: `rutaSurAPI`
- App: `taller`
- Framework: Django 5.2 + Django REST Framework
- Base de datos: MySQL 8 / MariaDB 10.6 o superior

---

## 1. Requisitos

- Python 3.10 o superior
- MySQL 8 o MariaDB 10.6 o superior, con un usuario que tenga permisos sobre la base `rutasur`
  (y `test_rutasur` si desea ejecutar las pruebas)
- Git
- Opcional: [Postman](https://www.postman.com/) o Thunder Client (VS Code) para la colección de pruebas

---

## 2. Instalación

### 2.1 Clonar el repositorio y crear el entorno virtual

```bash
git clone <URL-del-repositorio> rutaSurAPI
cd rutaSurAPI
python -m venv .venv
```

Activar el entorno:

- Linux / macOS: `source .venv/bin/activate`
- Windows (PowerShell): `.venv\Scripts\Activate.ps1`

### 2.2 Instalar dependencias

```bash
pip install -r requirements.txt
```

### 2.3 Configurar variables de entorno

Copie la plantilla y edítela:

```bash
cp .env.example .env          # en Windows: copy .env.example .env
```

Genere una `DJANGO_SECRET_KEY` nueva:

```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

Pegue el resultado en `DJANGO_SECRET_KEY` dentro de `.env`, junto con los datos de su base MySQL.
**El archivo `.env` no se sube al repositorio** (está en `.gitignore`).

| Variable | Descripción | Ejemplo |
|---|---|---|
| `DJANGO_SECRET_KEY` | Clave secreta de Django (obligatoria) | `k3j...` |
| `DJANGO_DEBUG` | `True` solo en desarrollo | `True` |
| `DJANGO_ALLOWED_HOSTS` | Hosts permitidos, separados por coma | `localhost,127.0.0.1` |
| `DB_NAME` | Nombre de la base de datos | `rutasur` |
| `DB_USER` | Usuario de MySQL | `rutasur_user` |
| `DB_PASSWORD` | Contraseña de MySQL | `********` |
| `DB_HOST` | Servidor de MySQL | `127.0.0.1` |
| `DB_PORT` | Puerto de MySQL | `3306` |

### 2.4 Crear la base de datos

Existen dos caminos. Elija **uno**.

**Opción A: importar el respaldo SQL (recomendada)**

El respaldo `db/rutasur_backup.sql` contiene la estructura de todas las tablas y los datos de prueba.

```bash
mysql -u root -p < db/rutasur_backup.sql
```

**Opción B: crear la base desde cero con migraciones**

```bash
mysql -u root -p -e "CREATE DATABASE rutasur CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
python manage.py migrate
python manage.py cargar_datos
```

`cargar_datos` es idempotente: puede ejecutarse varias veces sin duplicar registros.

### 2.5 Ejecutar el servidor

```bash
python manage.py runserver
```

La API queda disponible en `http://127.0.0.1:8000/api/`.

### 2.6 Ejecutar las pruebas automáticas

```bash
python manage.py test taller
```

Las pruebas usan una base temporal `test_rutasur` y cubren validaciones, roles, filtros y borrado protegido.

---

## 3. Autenticación (JWT)

La API exige un token en cada petición, excepto el login.

**Obtener tokens**

```http
POST /api/token/
Content-Type: application/json

{
  "username": "admin_rutasur",
  "password": "RutaSur#2026"
}
```

Respuesta `200 OK`:

```json
{
  "refresh": "eyJhbGciOiJIUzI1NiIs...",
  "access": "eyJhbGciOiJIUzI1NiIs..."
}
```

**Usar el token** en el encabezado de cada petición:

```http
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
```

**Renovar el token de acceso** (cuando expire, a los 30 minutos):

```http
POST /api/token/refresh/
Content-Type: application/json

{ "refresh": "eyJhbGciOiJIUzI1NiIs..." }
```

El token de renovación vence a las 24 horas.

---

## 4. Roles y permisos

Los roles se asignan con grupos de Django. Un superusuario se trata como Administrador.

| Recurso | Administrador | Técnico | Cliente |
|---|---|---|---|
| Clientes | CRUD completo | Solo consulta | Sin acceso |
| Categorías de servicio | CRUD completo | Solo consulta | Solo consulta |
| Vehículos | CRUD completo | GET, POST, PUT, PATCH | Solo consulta, **solo los suyos** |
| Órdenes de trabajo | CRUD completo | GET, POST, PUT, PATCH | Solo consulta, **solo las suyas** |

Un cliente se identifica por el correo de su usuario: solo ve los vehículos y órdenes cuyo propietario tiene ese mismo correo.
Si intenta acceder a un registro ajeno, recibe `404`, sin revelar que el registro existe.

---

## 5. Endpoints

| Recurso | Métodos | Ruta de colección | Ruta de detalle |
|---|---|---|---|
| Clientes | GET, POST, PUT, PATCH, DELETE | `/api/clientes/` | `/api/clientes/{id}/` |
| Categorías de servicio | GET, POST, PUT, PATCH, DELETE | `/api/categorias/` | `/api/categorias/{id}/` |
| Vehículos | GET, POST, PUT, PATCH, DELETE | `/api/vehiculos/` | `/api/vehiculos/{id}/` |
| Órdenes de trabajo | GET, POST, PUT, PATCH, DELETE | `/api/ordenes/` | `/api/ordenes/{id}/` |

**Filtro opcional** en categorías por estado activo:

- `GET /api/categorias/?activa=true`
- `GET /api/categorias/?activa=false`

### 5.1 Códigos HTTP

| Código | Cuándo ocurre |
|---|---|
| `200 OK` | Consulta, actualización o eliminación exitosa |
| `201 Created` | Creación exitosa |
| `400 Bad Request` | Un campo no cumple una validación de formato o de negocio |
| `401 Unauthorized` | Falta el token o no es válido |
| `403 Forbidden` | El rol del usuario no puede realizar la operación |
| `404 Not Found` | El ID indicado no existe |
| `409 Conflict` | No se puede eliminar porque tiene registros relacionados (por ejemplo, un vehículo con órdenes) |
| `415 / 406` | La petición no es JSON (formulario) o se solicita otro formato distinto de JSON |

### 5.2 Ejemplos de payload

**Crear cliente** — `POST /api/clientes/`

```json
{
  "rut": "21.456.782-2",
  "nombre": "Ana Pérez",
  "correo": "ana@ejemplo.cl",
  "telefono": "+56 9 5555 6666"
}
```

Respuesta `201 Created` (el RUT se guarda normalizado como `21456782-2`):

```json
{
  "id": 8,
  "rut": "21456782-2",
  "nombre": "Ana Pérez",
  "correo": "ana@ejemplo.cl",
  "telefono": "+56 9 5555 6666"
}
```

**Crear categoría** — `POST /api/categorias/`

```json
{
  "nombre": "Alineación y Balanceo",
  "descripcion": "Alineación de dirección y balanceo de ruedas.",
  "activa": true
}
```

**Crear vehículo** — `POST /api/vehiculos/`

```json
{
  "patente": "prba-12",
  "marca": "Toyota",
  "modelo": "Yaris",
  "anio": 2020,
  "propietario": 1
}
```

Respuesta `201 Created` (la patente se guarda en mayúsculas y sin guiones; el nombre del propietario se muestra solo de lectura):

```json
{
  "id": 5,
  "patente": "PRBA12",
  "marca": "Toyota",
  "modelo": "Yaris",
  "anio": 2020,
  "propietario": 1,
  "propietario_nombre": "Camila Rojas Muñoz"
}
```

**Crear orden de trabajo** — `POST /api/ordenes/`

```json
{
  "folio": "OT-2026-007",
  "vehiculo": 1,
  "categoria": 1,
  "diagnostico": "Ruido en suspensión delantera al pasar baches.",
  "costo_total": "45000.50",
  "estado": "INGRESADA"
}
```

Si `estado` no se envía, la orden queda `INGRESADA` por defecto. Estados válidos: `INGRESADA`, `EN_REPARACION`, `FINALIZADA`.

Respuesta `GET /api/ordenes/1/` (incluye IDs y datos descriptivos):

```json
{
  "id": 1,
  "folio": "OT-2026-001",
  "vehiculo": 1,
  "vehiculo_patente": "BCDF12",
  "categoria": 1,
  "categoria_nombre": "Mantención Preventiva",
  "diagnostico": "Cambio de aceite y filtros según kilometraje de 60.000 km.",
  "costo_total": "85000.00",
  "estado": "FINALIZADA",
  "fecha_creacion": "2026-12-17T15:02:04.533440-03:00"
}
```

**Actualización parcial** — `PATCH /api/ordenes/1/`

```json
{
  "estado": "FINALIZADA",
  "diagnostico": "Suspensión reparada: rótulas cambiadas y tren delantero alineado."
}
```

### 5.3 Ejemplos de error

Validación de formato — `400 Bad Request`:

```json
{
  "rut": ["Formato de RUT inválido. Use el formato 12345678-5 (sin espacios, con guion y dígito verificador)."]
}
```

Categoría inactiva — `400 Bad Request`:

```json
{
  "categoria": ["La categoría 'Diagnóstico Electrónico' está inactiva. No se pueden crear ni actualizar órdenes con ella."]
}
```

Registro inexistente — `404 Not Found`:

```json
{
  "detail": "No se encontró un registro con el ID indicado."
}
```

Eliminar una categoría con órdenes — `409 Conflict`:

```json
{
  "detail": "No se puede eliminar este registro porque tiene registros relacionados (por ejemplo, órdenes de trabajo)."
}
```

---

## 6. Reglas de negocio implementadas

| Recurso | Campo | Regla | Código si falla |
|---|---|---|---|
| Cliente | `rut` | Formato mínimo `12345678-5`, sin espacios y con guion verificador. Se normaliza quitando puntos y pasando la `K` a mayúscula. Debe ser único. | 400 |
| Cliente | `correo` | Único. | 400 |
| Vehículo | `patente` | Se normaliza a mayúsculas, sin espacios ni guiones. Al menos 6 caracteres alfanuméricos. Única. | 400 |
| Vehículo | `anio` | Entre 1960 y 2027. | 400 |
| Orden | `costo_total` | Estrictamente mayor a 0. | 400 |
| Orden | `categoria` | No se puede crear ni actualizar una orden con una categoría inactiva. | 400 |
| Orden | `diagnostico` | Si `estado` es `FINALIZADA`, el diagnóstico debe tener al menos 15 caracteres. | 400 |
| Todos | Borrado | No se puede eliminar un registro que tenga registros relacionados (`PROTECT`). | 409 |

---

## 7. Colección de pruebas (Postman / Thunder Client)

El archivo `coleccion/RutaSur_API.postman_collection.json` contiene **74 solicitudes con 105 aserciones** organizadas en:

1. **Autenticación JWT**: login exitoso, login fallido (401), renovación de token.
2. **Clientes**: CRUD exitoso (200/201), validaciones (400) y IDs inexistentes (404).
3. **Categorías**: CRUD, filtro por estado activo, validación de nombre único.
4. **Vehículos**: CRUD, normalización de patente, rangos de año, propietario inexistente.
5. **Órdenes**: CRUD, costo, categoría inactiva, regla de FINALIZADA, borrado protegido (409).
6. **Roles y seguridad**: 401 y 403 por rol, y verificación de que el cliente solo ve sus registros.

**Importar en Postman:** *Import* → seleccionar el archivo JSON. Antes de ejecutar, cargue los datos de prueba (`cargar_datos` o el respaldo SQL). La carpeta 6 depende de esos datos.

**Ejecutar desde la línea de comandos con Newman:**

```bash
npm install -g newman
newman run coleccion/RutaSur_API.postman_collection.json
```

La colección crea y elimina sus propios registros de prueba, por lo que puede ejecutarse varias veces.

---

## 8. Estructura del proyecto

```
rutaSurAPI/
├── manage.py
├── requirements.txt
├── .env.example                  # plantilla de variables de entorno (sin credenciales reales)
├── .gitignore
├── README.md
├── DESARROLLO_IA.md              # registro del uso de IA en el desarrollo
├── db/
│   └── rutasur_backup.sql        # exportación MySQL: estructura + datos de prueba
├── coleccion/
│   └── RutaSur_API.postman_collection.json
├── rutaSurAPI/                   # configuración del proyecto
│   ├── settings.py               # lee secretos desde .env
│   ├── urls.py                   # /admin/, /api/token/, /api/
│   ├── wsgi.py
│   └── asgi.py
└── taller/                       # app: clientes, categorías, vehículos, órdenes
    ├── models.py
    ├── serializers.py            # validaciones de campo (validate_<campo>) y de objeto (validate)
    ├── views.py                  # ViewSets CRUD
    ├── permisos.py               # control de acceso por rol
    ├── urls.py                   # enrutamiento REST
    ├── admin.py
    ├── tests.py                  # pruebas automáticas
    ├── migrations/
    │   └── 0001_initial.py
    └── management/commands/
        └── cargar_datos.py       # datos mínimos del enunciado (idempotente)
```

---

## 9. Usuarios de demostración

Creados por `cargar_datos` (solo para desarrollo; cambie estas contraseñas antes de desplegar):

| Usuario | Rol | Qué puede hacer |
|---|---|---|
| `admin_rutasur` | Administrador | CRUD completo |
| `tecnico_juan` | Técnico | Consulta todo; registra vehículos y órdenes |
| `cliente_camila` | Cliente | Consulta sus vehículos (BCDF12, JKLP45) y sus órdenes |

Contraseña de demostración: `RutaSur#2026`. Puede cambiarla con la variable `RUTASUR_DEMO_PASSWORD` antes de ejecutar `cargar_datos`.

---

## 10. Seguridad

- Ningún secreto está escrito en el código: `SECRET_KEY` y credenciales de MySQL se leen desde `.env`.
- `DEBUG` está desactivado por defecto.
- Todas las vistas exigen autenticación JWT y permisos por rol con denegación por defecto.
- Los clientes solo acceden a sus propios registros.
- La API solo acepta y responde JSON.
- Las contraseñas se guardan con hash y pasan los validadores de Django.

El detalle de las recomendaciones de seguridad y de las decisiones tomadas está en `DESARROLLO_IA.md`.
