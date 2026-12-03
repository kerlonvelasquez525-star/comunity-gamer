# Requerimientos de Nexus Community

## 1. Propósito

Este documento clasifica los requerimientos existentes de **Nexus Community**, una plataforma web social para jugadores que integra noticias, comunidades, foros, canales, mensajería, soporte y administración por equipos.

Los requerimientos fueron obtenidos de las rutas implementadas, la documentación funcional y técnica, las policies, los controladores y las pruebas del proyecto.

## 2. Requerimientos funcionales

### RF-01. Portal público

- El sistema debe mostrar una página pública principal.
- La portada debe presentar noticias oficiales destacadas, métricas generales y enlaces a noticias, comunidades y soporte.
- Si muestra el indicador de usuarios activos, debe calcularlo con sesiones autenticadas recientes; no debe presentarlo como presencia en tiempo real.
- Las noticias públicas deben obtenerse sin necesidad de pertenecer a un equipo.

### RF-02. Navegación de noticias públicas

- El sistema debe listar noticias oficiales de forma paginada.
- El sistema debe permitir actualizar el listado de noticias mediante una respuesta JSON.
- Un visitante debe poder consultar la página pública de noticias y soporte.

### RF-03. Comentarios públicos en noticias

- Un usuario autenticado y verificado debe poder comentar una noticia oficial.
- El autor autenticado debe poder editar o eliminar sus propios comentarios.
- Si un visitante intenta comentar, el sistema puede conservar temporalmente el comentario en sesión y solicitar autenticación o registro antes de publicarlo.

### RF-04. Registro e inicio de sesión

- El sistema debe permitir registrar usuarios.
- El correo debe cumplir un formato RFC válido; la validación de formato es independiente de la verificación posterior del buzón.
- La contraseña debe tener al menos 8 caracteres, una letra y un símbolo. La regla no exige mayúsculas ni números y no limita la contraseña a un máximo de 8 caracteres.
- La interfaz debe mostrar estos requisitos durante el registro y las operaciones de contraseña aplicables.
- El sistema debe permitir iniciar y cerrar sesión.
- El sistema debe permitir recuperar y restablecer contraseñas mediante correo.
- El sistema debe permitir confirmar la contraseña antes de realizar acciones protegidas.

### RF-05. Verificación de correo

- Las rutas protegidas deben requerir que el correo del usuario esté verificado.
- El sistema debe permitir solicitar nuevamente el correo de verificación.

### RF-06. Seguridad de autenticación

- El sistema debe admitir autenticación por contraseña.
- El sistema debe admitir autenticación de dos factores.
- El sistema debe generar y validar códigos de recuperación.
- El sistema debe admitir passkeys/WebAuthn.
- El sistema debe limitar los intentos de inicio de sesión y los procesos protegidos definidos con throttling.

### RF-07. Perfil y preferencias

- El usuario debe poder consultar y actualizar su nombre y correo.
- El usuario debe poder cambiar su contraseña.
- El usuario debe poder configurar la apariencia visual de su cuenta.
- El usuario debe poder administrar sesiones, dos factores y passkeys.
- El usuario debe poder eliminar su cuenta mediante un flujo validado.

### RF-08. Gestión de equipos

- Un usuario debe poder pertenecer a varios equipos.
- El sistema debe permitir crear y editar equipos cuando la policy lo autorice.
- El equipo debe tener un nombre, descripción y identificador único para la URL.
- El sistema debe mostrar el equipo seleccionado como contexto de las rutas internas.
- El sistema debe validar la pertenencia del usuario antes de permitir el acceso a un equipo.

### RF-09. Invitaciones y miembros

- El sistema debe permitir invitar usuarios a un equipo.
- El sistema debe permitir aceptar o rechazar invitaciones.
- El sistema debe permitir gestionar los miembros del equipo.
- El propietario o administrador autorizado debe poder asignar roles.
- El sistema debe permitir transferir la propiedad de un equipo.
- El sistema debe permitir retirar invitaciones vencidas mediante mantenimiento.

### RF-10. Dashboard de equipo

- El usuario miembro debe ver un dashboard del equipo seleccionado.
- El dashboard debe mostrar noticias recientes, comunidades, comentarios, incidencias abiertas, notificaciones y usuarios disponibles para chat.
- El dashboard debe aplicar las policies y permisos del equipo.

### RF-11. Noticias del equipo

- El sistema debe permitir crear, consultar, editar y eliminar noticias dentro de un equipo.
- Las noticias deben admitir título, contenido, categoría e imagen por URL o archivo.
- Los archivos de imagen deben validarse como imágenes permitidas y con el tamaño máximo establecido.
- El listado debe admitir búsqueda, filtros y paginación.
- Las noticias deben responder en HTML y, cuando corresponda, en JSON.

### RF-12. Comentarios de noticias y contenido

- El sistema debe permitir crear comentarios asociados a noticias y contenido del equipo.
- El autor autorizado debe poder editar y eliminar sus comentarios.
- El sistema debe distinguir entre comentarios públicos y comentarios internos del equipo.

### RF-13. Catálogo público de comunidades

- El sistema debe permitir explorar comunidades sin pertenecer al equipo.
- El catálogo debe admitir filtros por juego, plataforma, región, idioma, modalidad, horario, tipo, nivel, rango y estado.
- El sistema debe permitir consultar el detalle de una comunidad pública.
- Un usuario autenticado y verificado debe poder solicitar ingreso.
- El catálogo debe ofrecer una acción separada para crear una comunidad a usuarios autenticados y verificados.

### RF-14. Gestión de comunidades

- Un usuario autorizado debe poder crear, consultar, editar y eliminar comunidades dentro de un equipo.
- Un usuario autenticado y verificado debe poder crear una comunidad desde el catálogo público, sin que esa acción implique crear un equipo.
- La creación pública debe requerir un nombre y permitir elegir requisitos como juego, plataforma, región, idioma, modalidad, horario, tipo, nivel, rango, estado, capacidad e imagen.
- Una comunidad debe admitir nombre, descripción, imagen, juego, plataforma, región, idioma, modalidad, horario, tipo, nivel, rango y estado.
- El creador debe quedar registrado como administrador al crear la comunidad.
- El sistema debe permitir invitar miembros y aceptar o rechazar solicitudes.
- Los administradores deben poder cambiar el rol de miembros.
- La propiedad de una comunidad debe poder transferirse a otro miembro.

### RF-15. Publicaciones sociales

- El usuario autorizado debe poder crear, consultar, editar y eliminar publicaciones del equipo.
- El sistema debe validar el contenido de las publicaciones.
- El autor o rol autorizado debe poder administrar la publicación según la policy.

### RF-16. Reacciones

- Un usuario autorizado debe poder reaccionar a una publicación.
- El usuario debe poder activar o desactivar su reacción mediante una operación de alternancia.

### RF-17. Foros

- El sistema debe permitir crear, consultar, editar y eliminar foros dentro del equipo.
- La consulta y las modificaciones deben estar protegidas por autenticación, pertenencia y policies.

### RF-18. Hilos

- El sistema debe permitir crear, consultar, editar y eliminar hilos asociados a foros.
- Cada operación debe verificar los permisos del equipo y del recurso.

### RF-19. Aportes

- Los usuarios autorizados deben poder crear, consultar, editar y eliminar aportes.
- Los aportes deben quedar asociados al contexto del equipo correspondiente.

### RF-20. Canales de comunidad

- El sistema debe permitir crear, consultar, editar y eliminar canales dentro de un equipo.
- Los canales deben diferenciar entre texto y voz.
- Los usuarios autorizados deben poder consultar y enviar mensajes en un canal.
- Los autores o moderadores autorizados deben poder eliminar mensajes.

### RF-21. Chat privado

- Un usuario autenticado y verificado debe poder iniciar una conversación con otro usuario.
- El sistema debe impedir enviar mensajes privados al propio usuario.
- Los mensajes recibidos deben marcarse como leídos al abrir la conversación.
- Las conversaciones deben respetar las policies de mensajería.

### RF-22. Amistades

- El usuario debe poder buscar otros usuarios por nombre (hasta 100 caracteres) y filtrar el directorio por estado activo, inactivo o todos.
- El estado activo debe basarse en sesiones autenticadas recientes según el periodo configurado, no en una conexión en tiempo real.
- Los resultados no deben incluir al usuario actual ni relaciones de amistad existentes o pendientes.
- El usuario debe poder enviar solicitudes de amistad.
- El usuario receptor debe poder aceptar o rechazar una solicitud.
- El usuario autorizado debe poder eliminar una amistad existente.
- El sistema debe impedir realizar acciones de amistad sin autorización.

### RF-23. Notificaciones

- El sistema debe mostrar las notificaciones del usuario.
- El usuario debe poder marcar una notificación como leída.
- El usuario debe poder marcar todas las notificaciones como leídas.
- El usuario debe poder eliminar notificaciones.

### RF-24. Chatbot asistente

- El sistema debe proporcionar un chatbot protegido por autenticación y correo verificado.
- Las solicitudes al chatbot deben tener una limitación de 30 solicitudes por minuto.
- El asistente debe responder sobre funciones de la plataforma y orientar al usuario.

### RF-25. Incidencias y problemas

- El sistema debe permitir crear, consultar, editar y eliminar incidencias del equipo.
- Cada operación debe estar protegida por la pertenencia al equipo y la policy correspondiente.

### RF-26. Reportes de soporte

- El usuario autorizado debe poder crear reportes de soporte.
- El sistema debe listar, consultar, editar y eliminar reportes cuando corresponda.
- Los reportes deben admitir etiquetas.
- Los administradores autorizados deben poder responder reportes.
- Los usuarios autorizados deben poder votar una respuesta o reporte según las reglas implementadas.

### RF-27. Reportes de moderación

- Los usuarios autorizados deben poder crear reportes de moderación.
- Los administradores deben poder listar y consultar reportes.
- El estado debe limitarse a `pendiente`, `revisado` o `rechazado`.
- El sistema debe permitir cambiar el estado de un reporte.

### RF-28. Catálogos

- El sistema debe permitir administrar juegos.
- Los juegos deben relacionarse con plataformas e idiomas.
- El sistema debe permitir administrar plataformas, idiomas y etiquetas.
- Las operaciones deben realizar validación y autorización por equipo.

### RF-29. Noticias oficiales automáticas

- El sistema debe sincronizar noticias desde feeds RSS/XML oficiales.
- Debe soportar fuentes de PlayStation Blog, Xbox Wire y Nintendo News.
- La sincronización debe evitar importar duplicados mediante URL o hash SHA-256.
- Debe limitar la cantidad de noticias importadas por ejecución.
- La tarea debe ejecutarse automáticamente cada seis horas.
- Las ejecuciones programadas deben evitar solapamientos.

### RF-30. API opcional de directorio de comunidades

- El subproyecto independiente debe exponer rutas bajo `/api/communities`.
- Debe permitir listar todas las comunidades.
- Debe permitir consultar una comunidad por identificador.
- Debe permitir crear una comunidad.
- Debe permitir actualizar una comunidad.
- Debe permitir eliminar una comunidad.
- Los datos `name` y `description` deben ser texto no vacío.
- Los identificadores deben ser enteros positivos.

## 3. Requerimientos no funcionales

### RNF-01. Plataforma tecnológica

- La aplicación principal debe ejecutarse con PHP 8.3 o superior.
- Debe usar Laravel 13, Blade, Livewire y Fortify.
- El frontend debe compilarse con Vite.
- El directorio opcional debe ejecutar Node.js 20 o superior con TypeScript, Express y Prisma.

### RNF-02. Compatibilidad de bases de datos

- El sistema principal debe admitir la configuración de MySQL o SQLite.
- Debe ser compatible con otras conexiones admitidas por Laravel cuando estén configuradas.
- Community Directory debe usar SQLite por defecto y permitir configurar `DATABASE_URL`.

### RNF-03. Seguridad de acceso

- Las rutas internas deben exigir autenticación.
- Las operaciones sensibles deben exigir correo verificado.
- El contexto de equipo debe exigir pertenencia del usuario.
- Las operaciones sobre recursos deben usar policies y `Gate::authorize`.
- La interfaz no debe considerarse una barrera de seguridad: toda acción debe validar permisos en el servidor.

### RNF-04. Protección de datos

- Las contraseñas deben almacenarse con el mecanismo seguro definido por Laravel.
- Los mensajes privados deben cifrarse mediante el cast `encrypted` del modelo.
- Las sesiones deben invalidarse y regenerarse después de cerrar sesión.
- Las acciones críticas deben exigir confirmación de contraseña cuando la configuración lo determine.
- Las claves e información sensible no deben incluirse en el repositorio ni exponerse al cliente.
- Las credenciales y los registros generados por seeders de demostración no deben utilizarse en producción.

### RNF-05. Integridad y validación

- Toda entrada que modifique datos debe pasar por validación del servidor.
- Las relaciones de base de datos deben conservarse mediante claves foráneas y transacciones cuando corresponda.
- La creación de una comunidad debe registrar al creador y su rol sin dejar el estado a medias.
- Las operaciones destructivas deben estar limitadas al recurso y al equipo autorizados.

### RNF-06. Confidencialidad y privacidad

- Los datos internos no deben mostrarse a visitantes ni a miembros de otros equipos.
- El usuario debe recibir únicamente las notificaciones y conversaciones correspondientes.
- Los comentarios reservados para usuarios autenticados no deben publicarse antes de completar el acceso.

### RNF-07. Usabilidad

- La interfaz debe distinguir claramente las áreas pública, autenticada y administrativa.
- La navegación debe conservar el contexto del equipo seleccionado.
- Los errores de validación y autorización deben comunicarse al usuario.
- Las páginas administrativas deben ofrecer estados claros para creación, edición y confirmación de eliminación.
- El formulario de registro y los formularios de contraseña deben mostrar la política vigente: mínimo 8 caracteres, una letra y un símbolo.

### RNF-08. Rendimiento

- Los catálogos y listados grandes deben usar paginación.
- Las vistas deben evitar consultas innecesarias cargando relaciones cuando corresponda.
- Las noticias oficiales deben refrescarse sin recargar toda la página.
- El proceso de sincronización de noticias debe limitar resultados y evitar duplicados.

### RNF-09. Disponibilidad y robustez

- El sistema debe proporcionar la ruta `/up` para comprobación de estado de Laravel.
- Las fuentes externas de noticias deben fallar sin afectar a la operación básica de la aplicación.
- Los procesos repetibles deben evitar importaciones duplicadas.
- Las tareas programadas deben evitar ejecuciones solapadas.

### RNF-10. Mantenibilidad

- El código debe seguir la arquitectura y convenciones de Laravel.
- Los recursos deben separarse entre rutas, controladores, requests, modelos, policies y vistas.
- El código PHP debe pasar las reglas de formato de Pint.
- El código debe pasar el análisis de PHPStan/Larastan configurado por el proyecto.

### RNF-11. Calidad y pruebas

- Los cambios deben cubrirse con pruebas PHPUnit, preferentemente bajo `tests/Feature` o `tests/Unit`.
- La suite debe comprobar autenticación, equipos, invitaciones, perfiles, seguridad, chat y operaciones CRUD relevantes.
- Las pruebas deben ejecutarse con `composer test`.
- El frontend debe validarse mediante `npm run build`.
- El flujo completo de integración continua debe ejecutar formato, análisis estático y pruebas.

### RNF-12. Configuración y despliegue

- Las variables sensibles deben mantenerse en `.env`.
- Antes del despliegue debe generarse `APP_KEY`.
- Se debe ejecutar `npm run build`.
- Se debe enlazar `public/storage` para mostrar imágenes almacenadas localmente.
- `APP_DEBUG` debe permanecer desactivado en producción.
- `migrate:fresh --seed` no debe ejecutarse contra una base real.
- Las cuentas y contraseñas de demostración deben retirarse o cambiarse antes de publicar.
- Para contar usuarios activos en producción, la aplicación debe usar `SESSION_DRIVER=database`, `SESSION_TABLE=sessions` y tener ejecutadas las migraciones que crean la tabla `sessions`.

### RNF-13. Límites y tamaños

- Las imágenes subidas deben usar JPEG, JPG, PNG, WebP o GIF.
- Las imágenes deben tener un tamaño máximo de 4 MB.
- Las URLs de imágenes deben tener como máximo 2048 caracteres.
- Los títulos de noticias deben tener como máximo 180 caracteres.
- El contenido de noticias debe tener como máximo 10 000 caracteres.

### RNF-14. Tasa de solicitudes

- El inicio de sesión debe limitarse a cinco intentos por minuto por identificador e IP.
- El chatbot debe aceptar como máximo 30 solicitudes por minuto.
- La recuperación de contraseña debe respetar el intervalo de 60 segundos configurado.

### RNF-15. Compatibilidad e internacionalización

- El proyecto debe incluir archivos de traducción para español e inglés.
- Las vistas deben funcionar con los navegadores compatibles con las tecnologías utilizadas por Laravel y Vite.
- Los mensajes y errores deben aprovechar el sistema de traducciones de Laravel.

### RNF-16. API independiente

- Community Directory debe ejecutar su API en el puerto 3000 por defecto.
- El servicio debe validar JSON de entrada.
- Los errores deben responder mediante estados HTTP adecuados.
- La generación del esquema y las migraciones deben ser reproducibles mediante Prisma.

## 4. Trazabilidad principal

| Tipo | Fuentes del proyecto |
|---|---|
| Funcionales | `routes/web.php`, `routes/settings.php`, controladores de `app/Http/Controllers/`, models y policies |
| Usuarios y roles | `app/Concerns/HasTeams.php`, `app/Policies/`, equipo y middleware de pertenencia |
| Seguridad | Fortify, `config/fortify.php`, `app/Providers/FortifyServiceProvider.php`, middleware y validaciones |
| Datos e imágenes | migraciones y controladores de noticias y comunidades |
| API opcional | `community-directory/README.md`, `community-directory/src/` y `prisma/schema.prisma` |
| Calidad | `composer.json`, `phpunit.xml`, `tests/`, Pint y PHPStan |

## 5. Criterios de aceptación generales

Un requerimiento funcional se considera implementado cuando:

1. La ruta o operación existe y es accesible para el rol autorizado.
2. Los datos son validados antes de almacenarse.
3. Las policies y el contexto de equipo impiden accesos no autorizados.
4. La interfaz muestra el resultado o mensaje correspondiente.
5. Existe una prueba automática cuando el comportamiento es crítico.

Un requerimiento no funcional se considera cumplido cuando puede demostrarse mediante configuración, análisis de código, pruebas o ejecución real del despliegue.
