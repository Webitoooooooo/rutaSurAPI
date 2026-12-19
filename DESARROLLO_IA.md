Registro del uso de IA en el desarrollo

Proyecto: RutaSur Fleet & Service API (rutaSurAPI, app taller)
Asignatura: Programación Backend, Evaluación Sumativa 4
Estudiante: Kevin Alexis Muñoz Salazar
Fecha de elaboración: 18-12-2026

1. Herramienta utilizada

Usé Claude, un asistente de IA de Anthropic, en modo chat. Le pedí ayuda para generar código a partir de mis indicaciones, para revisar los errores que me salían al ejecutar el proyecto y para redactar la documentación. Revisé el código, lo ejecuté en mi equipo y comprobé que funciona con las pruebas automáticas, la colección de Postman y el respaldo SQL.

2. Registro de interacciones

Análisis del enunciado: pedí ayuda para ordenar los requisitos de la evaluación. Lo revisé punto por punto contra el enunciado.

Configuración: la IA me propuso la estructura del proyecto Django con Django REST Framework y la configuración que lee las credenciales desde un archivo .env. Verifiqué que el proyecto arrancara sin errores.

Modelos y migraciones: la IA generó los cuatro modelos. Apliqué las migraciones en mi MySQL.

Serializers y vistas: la IA generó las validaciones de RUT, patente, año, costo, categoría inactiva y la regla de FINALIZADA. Las probé con pruebas automáticas y con peticiones manuales.

Permisos por rol: la IA propuso los roles Administrador, Técnico y Cliente. Probé los códigos 401, 403 y 404 con cada usuario.

Borrado protegido: la IA propuso responder 409 cuando un registro tiene datos relacionados. Lo verifiqué con una prueba automática.

Datos de prueba: la IA generó el comando cargar_datos. Lo ejecuté dos veces para confirmar que no duplica registros.

Pruebas: la IA escribió las 29 pruebas de Django y la colección de Postman con 74 solicitudes. Corregí errores en la colección que aparecían al ejecutarla. Al final, ejecuté las pruebas y la colección con 105 comprobaciones sin fallos.

Documentación: la IA ayudó a redactar el README y este registro. Revisé que los ejemplos de respuesta coincidan con lo que devuelve la API en mi equipo.

3. Recomendaciones de seguridad consideradas

Las recomendaciones de seguridad que incorporé fueron:

No escribir la SECRET_KEY en el código: se lee desde el archivo .env.
No escribir la contraseña de la base de datos en el código: también se lee desde .env, y .env está en .gitignore.
DEBUG desactivado por defecto.
ALLOWED_HOSTS configurable.
Tokens JWT de vida corta: 30 minutos para el acceso y 24 horas para la renovación.
Permisos denegados por defecto: si un rol no está en el mapa de permisos, la API responde 403.
Un cliente solo puede ver sus propios vehículos y órdenes.
La API solo acepta y responde JSON.
Validadores de contraseña de Django activos.
Borrado protegido para no dejar órdenes sin vehículo ni categoría.

No implementé cookies seguras ni HSTS, porque necesitan HTTPS y en mi equipo no lo tengo. Tampoco implementé límite de intentos de login ni lista negra de tokens al cerrar sesión. Las dejé anotadas como pendientes para un despliegue real.

4. Revisión humana y decisiones propias

Decisiones de diseño: usé Python 3.12 en lugar de 3.15, porque Django 5.2 no era compatible con la versión más nueva que tenía instalada. Usé MySQL de XAMPP con un usuario propio para el proyecto, rutasur_user. Cargué los datos con migrate y cargar_datos en lugar de importar el respaldo, para no borrar tablas de otra base de datos que tengo en el mismo servidor.

Cambios al código generado por la IA: agregué la opción init_command en settings.py para activar el modo estricto de MariaDB, porque Django mostraba la advertencia mysql.W002.

Problemas y cómo los resolví:
El entorno virtual con Python 3.15 se quedó colgado en ensurepip. Lo resolví creando uno nuevo con Python 3.12.
Al ejecutar migrate salía "conexión rechazada": MySQL no estaba encendido. Lo resolví iniciando XAMPP.
Después salía "acceso denegado para rutasur_user": el usuario no existía. Lo creé desde phpMyAdmin.
Pegué líneas SQL en PowerShell por error y aparecieron errores. Las ejecuté después en phpMyAdmin.
En la colección de Postman, una petición daba 404 porque una variable estaba vacía. Lo resolví ejecutando antes la petición que la guarda.

Partes que no comprendí del todo y consulté en documentación oficial: [escribe aquí lo que consultaste de verdad, o escribe "ninguna"]

Declaro que revisé el código generado, lo ejecuté y puedo explicar su funcionamiento.

Firma: Kevin Alexis Muñoz Salazar
