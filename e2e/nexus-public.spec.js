// @ts-check
import { test, expect } from '@playwright/test';

const baseURL = process.env.PLAYWRIGHT_BASE_URL || 'http://127.0.0.1:8011';

/** @param {string} value */
function escapeRegExp(value) {
  return value.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

/** @type {Array<{ path: string, heading: RegExp }>} */
const publicPages = [
  { path: '/', heading: /Encuentra tu próxima partida/i },
  { path: '/noticias-publicas', heading: /Noticias oficiales/i },
  { path: '/comunidad-publica', heading: /Comunidades activas/i },
  { path: '/soporte-publico', heading: /Soporte y ayuda/i },
];

for (const { path, heading } of publicPages) {
  test(`carga la página pública ${path}`, async ({ page }) => {
    const response = await page.goto(`${baseURL}${path}`);

    expect(response?.status()).toBe(200);
    await expect(page.getByRole('heading', { level: 1, name: heading })).toBeVisible();
  });
}

test('el título, la marca y la tarjeta destacada se visualizan correctamente', async ({ page }, testInfo) => {
  await page.goto(`${baseURL}/`);

  await expect(page).toHaveTitle(/NEXUS COMMUNITY/i);
  await expect(page.locator('.brand-title').first()).toHaveText(/Nexus Community/i);
  await expect(page.getByRole('img', { name: /Nexus Community/i }).first()).toBeVisible();

  const activeSlide = page.locator('.carousel-slide.is-active');
  const image = activeSlide.locator('img');
  const overlay = activeSlide.locator('.carousel-slide-overlay');

  await expect(image).toBeVisible();
  await expect(overlay).toBeVisible();

  const imageBox = await image.boundingBox();
  const overlayBox = await overlay.boundingBox();
  const stageBox = await page.locator('.carousel-stage').boundingBox();

  if (imageBox === null || overlayBox === null || stageBox === null) {
    throw new Error('No se pudieron medir la imagen, el texto y el carrusel.');
  }

  expect(overlayBox.y).toBeGreaterThanOrEqual(imageBox.y + imageBox.height - 1);
  expect(overlayBox.y + overlayBox.height).toBeLessThanOrEqual(stageBox.y + stageBox.height + 1);

  await testInfo.attach('portada-desktop', {
    body: await page.screenshot({ fullPage: true }),
    contentType: 'image/png',
  });
});

/** @type {Array<[RegExp, string, RegExp]>} */
const navItems = [
  [/noticias/i, '/noticias-publicas', /Noticias oficiales/i],
  [/comunidad/i, '/comunidad-publica', /Comunidades activas/i],
  [/soporte/i, '/soporte-publico', /Soporte y ayuda/i],
];

for (const [label, path, heading] of navItems) {
  test(`la navegación principal abre ${path}`, async ({ page }) => {
    await page.goto(`${baseURL}/`);
    const nav = page.getByRole('navigation', { name: /Navegación principal/i });
    await nav.getByRole('link', { name: label }).first().click();

    await expect(page).toHaveURL(new RegExp(`${escapeRegExp(path)}$`));
    await expect(page.getByRole('heading', { level: 1, name: heading })).toBeVisible();
  });
}

test('el CTA de inicio de sesión lleva al formulario de acceso', async ({ page }) => {
  await page.goto(`${baseURL}/`);
  await page.locator('.cta-group').getByRole('link', { name: /Iniciar sesión/i }).first().click();

  await expect(page).toHaveURL(/\/login$/);
});

test('el CTA de registro lleva al formulario de creación de cuenta', async ({ page }) => {
  await page.goto(`${baseURL}/`);
  await page.locator('.cta-group').getByRole('link', { name: /Crear mi cuenta/i }).first().click();

  await expect(page).toHaveURL(/\/register$/);
});

test('las noticias oficiales muestran artículos y paginación si aplica', async ({ page }) => {
  await page.goto(`${baseURL}/noticias-publicas`);

  const cards = page.locator('.news-public-card');
  await expect(cards.first()).toBeVisible();

  const nextLink = page.getByRole('link', { name: /Siguiente/i }).first();
  if ((await nextLink.count()) > 0 && (await nextLink.isVisible())) {
    await nextLink.click();
    await expect(page).toHaveURL(/page=2/);
  }
});

test('comentar sin sesión abre el diálogo de autenticación y se cierra con Escape', async ({ page }) => {
  await page.goto(`${baseURL}/noticias-publicas`);

  const commentInput = page.getByLabel(/Escribe una respuesta/i).first();
  if ((await commentInput.count()) === 0) {
    test.skip(true, 'No hay formularios de comentario visibles');
  }

  await commentInput.fill('Prueba de acceso');
  await page.getByRole('button', { name: /Comentar/i }).first().click();

  const dialog = page.getByRole('dialog');
  await expect(dialog).toBeVisible();

  await page.keyboard.press('Escape');
  await expect(dialog).toBeHidden();
});

test('buscar comunidades filtra resultados, muestra estado vacío y limpia filtros', async ({ page }) => {
  await page.goto(`${baseURL}/comunidad-publica`);

  const cards = page.locator('.community-public-card');
  const initialCount = await cards.count();

  const searchBox = page.getByRole('searchbox', { name: /Buscar comunidad/i });
  const filterBtn = page.getByRole('button', { name: /Filtrar/i });

  if (initialCount > 0) {
    const firstCommunityName = (await cards.first().locator('h3').first().innerText()).trim();
    await searchBox.fill(firstCommunityName);
    await filterBtn.click();

    await expect(cards.first().locator('h3').first()).toContainText(firstCommunityName);

    const clearLink = page.getByRole('link', { name: /Limpiar/i }).first();
    if ((await clearLink.count()) > 0) {
      await clearLink.click();
      await expect(cards).toHaveCount(initialCount);
    }
  }

  await searchBox.fill('comunidad_inexistente_xyz_999');
  await filterBtn.click();
  await expect(page.getByText(/Todavía no hay comunidades públicas disponibles/i)).toBeVisible();
});

test('soporte muestra sus recursos de ayuda y permite volver al inicio', async ({ page }) => {
  await page.goto(`${baseURL}/soporte-publico`);

  const cards = page.locator('.news-public-card');
  await expect(cards.first()).toBeVisible();

  await page.getByRole('link', { name: /Volver al inicio/i }).first().click();
  await expect(page).toHaveURL(new RegExp(`^${escapeRegExp(baseURL)}/?$`));
});

test('la página principal no desborda horizontalmente en móvil', async ({ page }, testInfo) => {
  await page.setViewportSize({ width: 375, height: 812 });
  await page.goto(`${baseURL}/`);

  const fitsViewport = await page.evaluate(
    () => document.documentElement.scrollWidth <= document.documentElement.clientWidth
  );

  expect(fitsViewport).toBe(true);
  await testInfo.attach('portada-móvil', {
    body: await page.screenshot({ fullPage: true }),
    contentType: 'image/png',
  });
});