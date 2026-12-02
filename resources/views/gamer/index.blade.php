<x-layouts::app :title="$title">
    <div class="mx-auto max-w-7xl space-y-6 p-6 lg:p-10">
        <div class="flex flex-wrap items-end justify-between gap-4">
            <div><p class="text-sm font-semibold uppercase tracking-[0.18em] text-amber-600">{{ $team->name }}</p><h1 class="mt-2 text-3xl font-bold">{{ $title }}</h1></div>
            @if (Route::has($resource.'.create'))<a href="{{ route($resource.'.create', $team->slug) }}" class="rounded-lg bg-amber-500 px-4 py-2 font-semibold text-zinc-950 hover:bg-amber-400">Crear nuevo</a>@endif
        </div>
        @if (session('status'))<div class="rounded-lg border border-emerald-200 bg-emerald-50 p-3 text-sm text-emerald-800">{{ session('status') }}</div>@endif
        @if ($resource === 'amistades')
            <section class="space-y-4 rounded-xl border border-zinc-200 bg-white p-5 dark:border-zinc-700 dark:bg-zinc-900">
                <div>
                    <h2 class="text-xl font-semibold">Conectar con jugadores</h2>
                    <p class="mt-1 text-sm text-zinc-500">Busca usuarios de toda la plataforma y envíales una solicitud de amistad.</p>
                </div>
                <form method="GET" action="{{ route('amistades.index') }}" class="flex flex-wrap gap-3">
                    <input type="search" name="buscar" value="{{ request('buscar') }}" maxlength="100" placeholder="Buscar por nombre" aria-label="Buscar jugadores" class="min-w-56 flex-1 rounded-lg border-zinc-300 dark:border-zinc-600 dark:bg-zinc-800">
                    <button type="submit" class="rounded-lg bg-amber-500 px-4 py-2 font-semibold text-zinc-950 hover:bg-amber-400">Buscar</button>
                </form>
                <div class="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
                    @forelse ($players as $player)
                        <article class="flex items-center justify-between gap-3 rounded-lg border border-zinc-200 p-4 dark:border-zinc-700">
                            <span class="font-medium">{{ $player->name }}</span>
                            <form method="POST" action="{{ route('amistades.store') }}">
                                @csrf
                                <input type="hidden" name="amigo_id" value="{{ $player->id }}">
                                <button type="submit" class="rounded-lg bg-amber-500 px-3 py-2 text-sm font-semibold text-zinc-950 hover:bg-amber-400">Agregar</button>
                            </form>
                        </article>
                    @empty
                        <p class="text-sm text-zinc-500 sm:col-span-2 lg:col-span-3">No encontramos jugadores nuevos con ese nombre.</p>
                    @endforelse
                </div>
                {{ $players->links() }}
            </section>
            <h2 class="text-xl font-semibold">Solicitudes y amistades</h2>
        @endif
        <div class="grid gap-4 md:grid-cols-2">
            @forelse ($items as $item)
                @php
                    $otherUser = $resource === 'amistades'
                        ? ($item->user_id === auth()->id() ? $item->amigo : $item->usuario)
                        : null;
                    $itemTitle = match ($resource) {
                        'comunidad', 'foros', 'canales', 'plataformas', 'idiomas', 'etiquetas' => $item->nombre,
                        'juegos' => $item->titulo,
                        'reportes-soporte' => $item->asunto,
                        'reportes-moderacion' => 'Reporte #'.$item->id_reporte,
                        'notificaciones' => $item->tipo,
                        'amistades' => $otherUser?->name ?? 'Amistad',
                        default => $item->titulo ?? 'Contenido',
                    };
                    $itemText = $item->contenido ?? $item->descripcion ?? $item->asunto ?? data_get($item->data, 'message', '');
                @endphp
                <article class="rounded-xl border border-zinc-200 bg-white p-5 dark:border-zinc-700 dark:bg-zinc-900"><div class="flex items-start justify-between gap-4"><div><h2 class="font-semibold">{{ $itemTitle }}</h2><p class="mt-2 line-clamp-3 text-sm text-zinc-500">{{ $itemText }}</p></div>@if (isset($item->estado))<span class="rounded-full bg-amber-100 px-2 py-1 text-xs font-semibold text-amber-800">{{ $item->estado }}</span>@endif</div>
                    @if ($resource === 'amistades')
                        <div class="mt-4 flex flex-wrap gap-2">
                            @if ($item->estado === 'pendiente' && $item->amigo_id === auth()->id())
                                <form method="POST" action="{{ route('amistades.accept', $item) }}">@csrf @method('PATCH')<button class="rounded-lg bg-emerald-600 px-3 py-2 text-sm font-semibold text-white">Aceptar</button></form>
                                <form method="POST" action="{{ route('amistades.reject', $item) }}">@csrf @method('PATCH')<button class="rounded-lg border border-zinc-300 px-3 py-2 text-sm font-semibold dark:border-zinc-600">Rechazar</button></form>
                            @elseif ($item->estado === 'aceptada')
                                <a href="{{ route('chat.show', $otherUser) }}" class="text-sm font-semibold text-amber-600">Enviar mensaje</a>
                            @elseif ($item->estado === 'pendiente')
                                <span class="text-sm text-zinc-500">Solicitud enviada</span>
                            @endif
                        </div>
                    @endif
                    @if (Route::has($resource.'.show'))<div class="mt-5 flex items-center justify-between"><a class="text-sm font-semibold text-amber-600" href="{{ route($resource.'.show', [$team->slug, $item]) }}">Abrir detalle</a>@can('update', [$item, $team]) @if (Route::has($resource.'.edit'))<a class="text-sm text-zinc-500 hover:text-zinc-900 dark:hover:text-white" href="{{ route($resource.'.edit', [$team->slug, $item]) }}">Editar</a>@endif @endcan</div>@endif
                </article>
            @empty
                <p class="rounded-xl border border-dashed border-zinc-300 p-8 text-sm text-zinc-500">No hay contenido en este equipo todavia.</p>
            @endforelse
        </div>
        <div>{{ $items->links() }}</div>
    </div>
</x-layouts::app>
