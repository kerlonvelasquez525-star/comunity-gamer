<?php

namespace Tests\Feature;

use App\Models\Amistad;
use App\Models\Comunidad;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class CommunityConnectionsTest extends TestCase
{
    use RefreshDatabase;

    public function test_verified_user_can_create_a_public_community_with_selected_requirements(): void
    {
        $user = User::factory()->create(['name' => 'Creador']);

        $this->actingAs($user)
            ->get(route('public-comunidad.create'))
            ->assertOk()
            ->assertSee('Crear comunidad')
            ->assertSee(route('public-comunidad.store'));

        $this->post(route('public-comunidad.store'), [
            'nombre' => 'Squad LATAM',
            'juego_principal' => 'Valorant',
            'plataforma' => 'PC',
            'region' => 'LATAM',
            'modalidad' => 'Competitiva',
            'tipo' => 'publica',
            'nivel' => 'Competitivo',
            'estado' => 'Abierta',
            'max_miembros' => 20,
        ])->assertRedirect(route('public-comunidad.index'));

        $community = Comunidad::query()->where('nombre', 'Squad LATAM')->firstOrFail();

        $this->assertSame($user->personalTeam()->id, $community->team_id);
        $this->assertSame($user->id, $community->creador_id);
        $this->assertDatabaseHas('miembros_comunidad', [
            'comunidad_id' => $community->id,
            'user_id' => $user->id,
            'rol' => 'admin',
        ]);
        $this->assertDatabaseHas('comunidades', [
            'id' => $community->id,
            'juego_principal' => 'Valorant',
            'plataforma' => 'PC',
            'region' => 'LATAM',
            'modalidad' => 'Competitiva',
            'max_miembros' => 20,
        ]);
    }

    public function test_public_community_directory_does_not_expose_private_communities(): void
    {
        Comunidad::create(['nombre' => 'Comunidad visible', 'tipo' => 'publica']);
        Comunidad::create(['nombre' => 'Comunidad privada', 'tipo' => 'privada']);

        $this->get(route('public-comunidad.index'))
            ->assertOk()
            ->assertSee('Comunidad visible')
            ->assertDontSee('Comunidad privada');
    }

    public function test_users_can_find_players_and_manage_friend_requests_across_teams(): void
    {
        $player = User::factory()->create(['name' => 'Jugador buscado']);
        $otherPlayer = User::factory()->create(['name' => 'Otra persona']);
        $user = User::factory()->create(['name' => 'Usuario actual']);

        $this->actingAs($user)
            ->get(route('amistades.index', ['buscar' => 'Jugador']))
            ->assertOk()
            ->assertSee('Jugador buscado')
            ->assertDontSee($player->email)
            ->assertDontSee('Otra persona');

        $this->post(route('amistades.store'), ['amigo_id' => $player->id])
            ->assertRedirect()
            ->assertSessionHas('status', 'Solicitud enviada.');

        $request = Amistad::query()->where('user_id', $user->id)->where('amigo_id', $player->id)->firstOrFail();

        $this->actingAs($user)
            ->patch(route('amistades.accept', $request))
            ->assertForbidden();

        $this->actingAs($player)
            ->get(route('amistades.index'))
            ->assertOk()
            ->assertSee('Usuario actual')
            ->assertSee('Aceptar');

        $this->patch(route('amistades.accept', $request))
            ->assertRedirect();

        $this->assertDatabaseHas('amistades', [
            'id' => $request->id,
            'estado' => 'aceptada',
        ]);
        $this->assertDatabaseMissing('team_members', [
            'user_id' => $player->id,
            'team_id' => $user->personalTeam()->id,
        ]);
    }
}
