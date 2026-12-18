# Registro del uso de IA en el desarrollo

Proyecto: **RutaSur Fleet & Service API** (`rutaSurAPI`, app `taller`)
Asignatura: Programación Backend · Evaluación Sumativa 4
Estudiante: **[completar nombre]**
Fecha de elaboración: **[completar fecha]**

---

## 1. Herramienta utilizada

- **Herramienta:** Claude (asistente de IA de Anthropic), en modalidad de chat.
- **Uso:** generación de código a partir de instrucciones del estudiante, revisión de errores de ejecución y redacción de documentación.
- **Criterio aplicado:** la IA propuso código; el estudiante debe comprenderlo, ejecutarlo y poder explicarlo en la defensa. Todo lo que aparece en el repositorio fue probado (pruebas automáticas, colección de Postman y respaldo SQL restaurado en MySQL).

---

## 2. Registro de interacciones

| Etapa | Qué se solicitó a la IA | Resultado generado | Revisión y validación realizada |
|---|---|---|---|
| Análisis del enunciado | Leer el Word de la evaluación y el proyecto de referencia (`apiProject_terminado`) como guía de estilo, sin copiar su nivel de complejidad | Lista de requisitos del enunciado y de las decisiones de diseño | Verificación punto por punto contra la rúbrica del enunciado |
| Configuración | Proyecto Django con DRF, `settings.py` leyendo secretos desde `.env` | `settings.py`, `urls.py`, `.env.example`, `requirements.txt`, `.gitignore` | `manage.py check` sin errores; secretos fuera del código |
| Modelos | Cuatro modelos con las FK, `related_name`, `on_delete` y estados indicados en el enunciado | `taller/models.py` y migración `0001_initial` | `makemigrations --check` sin cambios pendientes; migración aplicada en MySQL |
| Serializers | Validaciones de RUT, patente, año, costo, categoría inactiva y regla de FINALIZADA; campos descriptivos de lectura | `taller/serializers.py` | Pruebas automáticas por cada regla y pruebas manuales con `curl` |
| Vistas y permisos | ViewSets CRUD, roles (Administrador, Técnico, Cliente), filtro por cliente, filtro `?activa=` | `taller/views.py`, `taller/permisos.py` | Pruebas de 401, 403 y 404 con usuarios de cada rol |
| Borrado seguro | Manejar `ProtectedError` para no devolver error 500 al borrar registros relacionados | Respuesta `409 Conflict` con mensaje en JSON | Prueba automática y prueba en la colección |
| Datos de prueba | Comando `cargar_datos` idempotente con 3 clientes, 3 categorías, 4 vehículos, 6 órdenes y 3 usuarios | `taller/management/commands/cargar_datos.py` | Ejecutado dos veces para confirmar que no duplica registros |
| Pruebas | Pruebas de Django y colección Postman | `taller/tests.py` (29 pruebas) y colección (74 solicitudes, 105 aserciones) | Ambas suites pasan. La colección se ejecutó con Newman y se verificó que es repetible |
| Corrección de errores | Diagnóstico de fallos en la colección: URL como objeto, comparación de cabecera `Content-Type` y variables no declaradas | Ajustes en el generador de la colección | Nueva ejecución completa sin fallos |
| Respaldo SQL | Exportar estructura y datos desde MySQL | `db/rutasur_backup.sql` | Restaurado en una base vacía y verificados los conteos |
| Documentación | README con instalación, endpoints y payloads; este registro | `README.md`, `DESARROLLO_IA.md` | Ejemplos de payload y respuestas tomados de la API real |

> **Nota para el estudiante:** complete o ajuste esta tabla con sus propias instrucciones (prompts) y con los cambios que usted hizo al código generado. Si la IA se usó en otras sesiones, regístrelas aquí también.

---

## 3. Recomendaciones de seguridad consideradas

El criterio 3.1.2 exige codificar la autenticación considerando recomendaciones de seguridad generadas por herramientas de IA. Estas son las recomendaciones que se incorporaron y cómo se aplicaron.

| # | Recomendación | Cómo se aplicó | Dónde está |
|---|---|---|---|
| 1 | No escribir la `SECRET_KEY` en el código fuente | Se lee desde `DJANGO_SECRET_KEY`. Si falta, el proyecto no arranca y muestra un mensaje claro | `rutaSurAPI/settings.py` |
| 2 | No escribir credenciales de base de datos en el código | Usuario y contraseña de MySQL leídos desde `.env` | `settings.py`, `.env.example` |
| 3 | Excluir credenciales del repositorio Git | `.env` está en `.gitignore`; el repositorio solo incluye `.env.example` | `.gitignore` |
| 4 | Desactivar `DEBUG` por defecto | `DJANGO_DEBUG` vale `False` salvo que se indique lo contrario | `settings.py` |
| 5 | Limitar los hosts permitidos | `ALLOWED_HOSTS` configurable por variable de entorno | `settings.py` |
| 6 | Usar tokens de vida corta | Token de acceso de 30 minutos y de renovación de 24 horas | `SIMPLE_JWT` en `settings.py` |
| 7 | Denegar por defecto | Todas las vistas exigen autenticación; si un rol no aparece en el mapa de permisos, el acceso se rechaza con 403 | `taller/permisos.py`, `taller/views.py` |
| 8 | Evitar acceso a datos ajenos (IDOR) | Un cliente solo ve sus vehículos y órdenes; el registro ajeno responde 404, sin confirmar que existe | `filtrar_por_cliente` en `taller/views.py` |
| 9 | Aceptar solo JSON | `JSONParser` y `JSONRenderer` como únicos formatos, lo que evita entradas en formularios | `REST_FRAMEWORK` en `settings.py` |
| 10 | Validar contraseñas robustas | Validadores de contraseña de Django activos; las contraseñas se guardan con hash | `AUTH_PASSWORD_VALIDATORS` |
| 11 | No exponer detalles internos en errores | Mensajes de error controlados; no se muestran trazas de Python | Serializers y vistas |
| 12 | Mantener la integridad de los datos | Borrado protegido (`PROTECT`) para no dejar órdenes huérfanas | `taller/models.py`, `RecursoProtegido` |

### Recomendaciones consideradas y no implementadas

Estas recomendaciones son relevantes en producción, pero se dejaron fuera del alcance de la evaluación:

- **Cookies seguras y HSTS** (`SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`, `SECURE_HSTS_SECONDS`): requieren HTTPS, que no existe en el entorno local.
- **Limitación de intentos de login** (por ejemplo con `django-axes` o `DRF throttling`): protegería contra fuerza bruta.
- **Lista negra de tokens al cerrar sesión** (`rest_framework_simplejwt.token_blacklist`): permitiría invalidar un refresh token antes de que venza.
- **Contraseñas de demostración**: `cargar_datos` usa una contraseña de demostración. Debe cambiarse antes de desplegar.

---

## 4. Revisión humana y decisiones propias

Esta sección debe completarla el estudiante con sus propias decisiones.

- **Decisiones de diseño tomadas por el estudiante:** [completar]
- **Cambios realizados al código generado por la IA:** [completar]
- **Problemas encontrados y cómo se resolvieron:** [completar]
- **Partes que no se comprendieron del todo y se investigaron en la documentación oficial:** [completar]

Declaro que revisé el código generado, lo ejecuté y puedo explicar su funcionamiento.

Firma: **[completar]**
