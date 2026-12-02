<x-layouts::app :title="__('Buscar jugadores')">
    <div class="mx-auto max-w-7xl space-y-6 p-6 lg:p-10">
        <header class="flex flex-wrap items-end justify-between gap-4">
            <div>
                <p class="text-sm font-semibold uppercase tracking-[0.18em] text-amber-600">Comunidad global</p>
                <h1 class="mt-2 text-3xl font-bold">Buscar jugadores</h1>
                <p class="mt-2 text-sm text-zinc-500 dark:text-zinc-400">Encuentra usuarios activos e inactivos y envía solicitudes de amistad.</p>
            </div>
            <a href="{{ route('amistades.index') }}" class="rounded-lg border border-zinc-300 px-4 py-2 font-semibold dark:border-zinc-600">Ver amistades y solicitudes</a>
        </header>

        @if (session('status'))
            <div role="status" class="rounded-lg border border-emerald-200 bg-emerald-50 p-3 text-sm text-emerald-800">{{ session('status') }}</div>
        @endif

        <form method="GET" action="{{ route('jugadores.index') }}" class="grid gap-4 rounded-xl border border-zinc-200 bg-white p-5 dark:border-zinc-700 dark:bg-zinc-900 sm:grid-cols-[1fr_220px_auto]">
            <label class="text-sm font-medium">
                Buscar por nombre
                <input type="search" name="buscar" value="{{ request('buscar') }}" maxlength="100" placeholder="Ej. ShadowKnight" class="mt-2 block w-full rounded-lg border-zinc-300 dark:border-zinc-600 dark:bg-zinc-800">
            </label>
            <label class="text-sm font-medium">
                Estado
                <select name="estado" class="mt-2 block w-full rounded-lg border-zinc-300 dark:border-zinc-600 dark:bg-zinc-800">
                    <option value="todos" @selected($activityFilter === 'todos')>Activos e inactivos</option>
                    <option value="activos" @selected($activityFilter === 'activos')>Activos ahora</option>
                    <option value="inactivos" @selected($activityFilter === 'inactivos')>Inactivos</option>
                </select>
            </label>
            <button type="submit" class="self-end rounded-lg bg-amber-500 px-5 py-2 font-semibold text-zinc-950 hover:bg-amber-400">Buscar</button>
        </form>

        <section aria-label="Resultados de jugadores" class="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            @forelse ($players as $player)
                <article class="flex items-center justify-between gap-4 rounded-xl border border-zinc-200 bg-white p-5 dark:border-zinc-700 dark:bg-zinc-900">
                    <div class="flex min-w-0 items-center gap-3">
                        <span class="flex size-11 shrink-0 items-center justify-center rounded-full bg-zinc-100 text-lg font-bold dark:bg-zinc-800">
                            {{ strtoupper(substr($player->name, 0, 1)) }}
                        </span>
                        <div class="min-w-0">
                            <h2 class="truncate font-semibold">{{ $player->name }}</h2>
                            <span @class([
                                'mt-1 inline-flex items-center gap-1 text-xs font-medium',
                                'text-emerald-600' => filled($player->last_activity),
                                'text-zinc-500' => blank($player->last_activity),
                            ])>
                                <span class="size-2 rounded-full {{ filled($player->last_activity) ? 'bg-emerald-500' : 'bg-zinc-400' }}"></span>
                                {{ filled($player->last_activity) ? 'Activo' : 'Inactivo' }}
                            </span>
                        </div>
                    </div>
                    <form method="POST" action="{{ route('amistades.store') }}">
                        @csrf
                        <input type="hidden" name="amigo_id" value="{{ $player->id }}">
                        <button type="submit" class="rounded-lg bg-amber-500 px-3 py-2 text-sm font-semibold text-zinc-950 hover:bg-amber-400">Agregar</button>
                    </form>
                </article>
            @empty
                <p class="rounded-xl border border-dashed border-zinc-300 p-8 text-sm text-zinc-500 sm:col-span-2 lg:col-span-3">
                    No encontramos usuarios nuevos con esos filtros. Prueba con otro nombre o estado.
                </p>
            @endforelse
        </section>

        @if ($players->hasPages())
            {{ $players->links() }}
        @endif
    </div>
</x-layouts::app>
