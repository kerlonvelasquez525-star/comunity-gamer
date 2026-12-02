<?php

namespace App\Http\Controllers;

use App\Models\User;
use App\Services\ActiveUserCounter;
use Illuminate\Http\Request;
use Symfony\Component\HttpFoundation\Response;

class UserDiscoveryController extends Controller
{
    public function index(Request $request, ActiveUserCounter $activeUserCounter): Response
    {
        $validated = $request->validate([
            'buscar' => ['nullable', 'string', 'max:100'],
            'estado' => ['nullable', 'string', 'in:todos,activos,inactivos'],
        ]);

        $user = $request->user();
        $activeSessions = $activeUserCounter->activeSessionsByUser();

        $players = User::query()
            ->leftJoinSub($activeSessions, 'active_sessions', fn ($join) => $join->on('users.id', '=', 'active_sessions.user_id'))
            ->select(['users.id', 'users.name', 'active_sessions.last_activity'])
            ->where('users.id', '!=', $user->id)
            ->whereDoesntHave('amistades', fn ($query) => $query->where('amigo_id', $user->id))
            ->whereDoesntHave('amistadesRecibidas', fn ($query) => $query->where('user_id', $user->id))
            ->when(
                filled($validated['buscar'] ?? null),
                fn ($query) => $query->where('users.name', 'like', '%'.$validated['buscar'].'%'),
            )
            ->when(
                ($validated['estado'] ?? 'todos') === 'activos',
                fn ($query) => $query->whereNotNull('active_sessions.last_activity'),
            )
            ->when(
                ($validated['estado'] ?? 'todos') === 'inactivos',
                fn ($query) => $query->whereNull('active_sessions.last_activity'),
            )
            ->orderByRaw('active_sessions.last_activity IS NULL')
            ->orderByDesc('active_sessions.last_activity')
            ->orderBy('users.name')
            ->paginate(12)
            ->withQueryString();

        return $request->expectsJson()
            ? response()->json($players)
            : response()->view('pages.auth.jugadores', [
                'players' => $players,
                'activityFilter' => $validated['estado'] ?? 'todos',
            ]);
    }
}
