# Nexus Community

Nexus Community es una plataforma social para jugadores: permite descubrir comunidades, publicar contenido, conversar, crear equipos, participar en foros y reportar problemas.

La aplicación principal está construida con Laravel, Livewire, Fortify, Blade y Vite. El servicio opcional `community-directory/` es un API independiente en TypeScript y Prisma.

La descripción de funcionalidades está en [docs/funcionalidades.md](docs/funcionalidades.md) y el detalle técnico en [docs/informe-proyecto.md](docs/informe-proyecto.md).

## Requisitos

- PHP 8.3 o superior y Composer.
- Node.js y npm.
- MySQL/MariaDB, o SQLite con la extensión PHP correspondiente.

## Instalación local

Desde la raíz del repositorio:

```powershell
composer install
Copy-Item .env.example .env
php artisan key:generate
```

Configura la conexión de base de datos en `.env` antes de migrar. El ejemplo usa MySQL; para SQLite, establece `DB_CONNECTION=sqlite` y `DB_DATABASE` a una ruta de archivo SQLite existente o nueva.

```powershell
php artisan migrate --seed
npm ci
npm run build
php artisan storage:link
```

El seeder carga datos de demostración; úsalo únicamente en un entorno de desarrollo o prueba. Para ejecutar la aplicación:

```powershell
php artisan serve
```

En otra terminal, `npm run dev` inicia Vite con recarga de recursos frontend.

## Despliegue y usuarios activos

El contador de usuarios activos de la portada consulta las sesiones autenticadas recientes. En producción, configura `SESSION_DRIVER=database` y `SESSION_TABLE=sessions` en el entorno de la aplicación. La tabla `sessions` se crea con las migraciones de Laravel.

Después de actualizar el código o las variables en AlwaysData, ejecuta desde la raíz de Laravel:

```bash
php artisan migrate --force
php artisan optimize:clear
php artisan config:cache
```

Confirma que el despliegue usa la misma base de datos configurada en `DB_*`. No ejecutes `php artisan db:seed` en producción: esos usuarios son datos de demostración.

### Datos demo para desarrollo

Para poblar una base local con datos de prueba de usuarios, equipos, noticias, comunidades, publicaciones, soporte y notificaciones, ejecuta:

```bash
php artisan db:seed --class=DemoDataSeeder
```

El seeder reutiliza el conjunto demo de `DatabaseSeeder`, es idempotente y se niega a ejecutarse con `APP_ENV=production`. Las cuentas de prueba usan la contraseña `password123`; la cuenta principal es `admin@nexuscommunity.test` y los correos `@nexuscommunity.test` son direcciones ficticias que no reciben correo. No ejecutes este seeder en una base con datos reales.

### Correo de invitación a equipos

Las invitaciones se envían en la misma solicitud (no requieren un worker de colas). El mailer `log` solo escribe en los logs y no entrega correos; la aplicación bloqueará la invitación si está seleccionado. En las variables de entorno del hosting configura `APP_ENV=production`, `APP_DEBUG=false`, `APP_URL` con la URL HTTPS pública y las credenciales SMTP del proveedor:

```dotenv
MAIL_MAILER=smtp
MAIL_SCHEME=smtp
MAIL_HOST=<host-smtp-del-proveedor>
MAIL_PORT=<puerto-del-proveedor>
MAIL_USERNAME=<usuario-smtp>
MAIL_PASSWORD=<secreto-smtp>
MAIL_FROM_ADDRESS=<remitente-verificado>
MAIL_FROM_NAME="Nexus Community"
```

Usa el esquema, puerto y remitente indicados por tu proveedor; guarda las credenciales solo en el panel seguro del hosting, nunca en Git. Luego ejecuta `php artisan optimize:clear` y `php artisan config:cache`. Si el destinatario ya tiene cuenta, la invitación también aparece en sus notificaciones internas; si aún no está registrado, la recibirá por correo y podrá registrarse con esa misma dirección. Si falla el transporte SMTP, no se conserva una invitación pendiente falsa y la pantalla muestra un error. En producción, verifica también la carpeta de spam y la configuración SPF/DKIM del dominio remitente.

## Verificación

```powershell
composer test
npm run build
```

`composer test` ejecuta Pint, PHPStan y la suite PHPUnit. La compilación frontend se valida por separado con Vite.

## Directorio de comunidades opcional

El API independiente tiene su propia instalación, configuración de base de datos y comandos. Consulta [community-directory/README.md](community-directory/README.md); no es necesario para ejecutar Laravel.
