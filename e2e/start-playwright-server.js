import { closeSync, existsSync, mkdirSync, openSync } from 'node:fs';
import { spawn, spawnSync } from 'node:child_process';
import { dirname, resolve } from 'node:path';
import process from 'node:process';

const root = process.cwd();
const databasePath = resolve(root, 'database', 'playwright.sqlite');

mkdirSync(dirname(databasePath), { recursive: true });

if (!existsSync(databasePath)) {
  closeSync(openSync(databasePath, 'a'));
}

const env = {
  ...process.env,
  APP_ENV: 'testing',
  DB_CONNECTION: 'sqlite',
  DB_DATABASE: databasePath,
  DB_URL: '',
  CACHE_STORE: 'array',
  SESSION_DRIVER: 'array',
  QUEUE_CONNECTION: 'sync',
  MAIL_MAILER: 'array',
};

const migration = spawnSync(
  'php',
  ['artisan', 'migrate:fresh', '--seed', '--force'],
  { cwd: root, env, stdio: 'inherit' },
);

if (migration.error) {
  throw migration.error;
}

if (migration.status !== 0) {
  process.exit(migration.status ?? 1);
}

const server = spawn(
  'php',
  ['artisan', 'serve', '--host=127.0.0.1', '--port=8011'],
  { cwd: root, env, stdio: 'inherit' },
);

let stopping = false;

function stopServer() {
  if (stopping) {
    return;
  }

  stopping = true;
  if (server.exitCode === null) {
    server.kill('SIGTERM');
  }
}

process.on('SIGINT', stopServer);
process.on('SIGTERM', stopServer);

server.on('error', (error) => {
  console.error('No se pudo iniciar el servidor Laravel para Playwright:', error);
  process.exitCode = 1;
});

server.on('exit', (code) => {
  process.exitCode = code ?? 0;
});
