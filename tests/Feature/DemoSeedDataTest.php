<?php

namespace Tests\Feature;

use App\Models\Juego;
use App\Models\noticias;
use App\Models\NoticiasComentario;
use App\Models\Publicacion;
use App\Models\User;
use Database\Seeders\DemoDataSeeder;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\Artisan;
use Illuminate\Support\Facades\DB;
use Tests\TestCase;

class DemoSeedDataTest extends TestCase
{
    use RefreshDatabase;

    public function test_database_seed_creates_a_realistic_demo_dataset(): void
    {
        $this->artisan('db:seed', ['--class' => DemoDataSeeder::class])->assertSuccessful();

        $this->assertGreaterThanOrEqual(30, User::count());
        $this->assertGreaterThanOrEqual(30, noticias::query()->whereNull('team_id')->where('es_oficial', true)->count());
        $this->assertGreaterThanOrEqual(60, NoticiasComentario::count());
    }

    public function test_public_homepage_uses_demo_user_statistics(): void
    {
        $this->artisan('db:seed')->assertSuccessful();

        $usersCount = User::count();
        $officialNewsCount = noticias::query()->whereNull('team_id')->where('es_oficial', true)->count();
        $postCount = Publicacion::query()->count() + $officialNewsCount;
        $activeUser = User::query()->firstOrFail();

        DB::table('sessions')->insert([
            'id' => 'active-homepage-session',
            'user_id' => $activeUser->id,
            'payload' => 'active',
            'last_activity' => now()->timestamp,
        ]);

        $telemetry = $usersCount > 0 ? round((1 / $usersCount) * 100, 1) : 0;

        $this->get('/')->assertOk()
            ->assertSee('>1<', false)
            ->assertSee((string) $postCount)
            ->assertSee(str_replace('.', ',', (string) $telemetry).'%');
    }

    public function test_public_community_page_displays_database_community_cards(): void
    {
        $this->artisan('db:seed')->assertSuccessful();

        $homepage = $this->get('/');

        $homepage->assertOk()
            ->assertDontSee('Zona de Squad')
            ->assertDontSee('Estrategia y Guias')
            ->assertDontSee('Torneos Nexus')
            ->assertSee('NEXUS // ACTUALIZACIONES')
            ->assertSee('Noticias oficiales');

        $this->get(route('public-comunidad.index'))->assertOk()
            ->assertSee('Zona de Squad')
            ->assertSee('Estrategia y Guias')
            ->assertSee('Torneos Nexus')
            ->assertSee('Iniciar sesión para solicitar ingreso');
    }

    public function test_seeded_communities_and_game_platforms_are_gamer_specific(): void
    {
        $this->assertSame(0, Artisan::call('db:seed'));

        $this->assertDatabaseHas('comunidades', [
            'nombre' => 'Arena Creativa',
            'juego_principal' => 'Super Smash Bros. Ultimate',
            'plataforma' => 'Nintendo Switch',
            'rango' => 'Oro',
        ]);

        $valorant = Juego::query()->where('titulo', 'Valorant')->firstOrFail();
        $smash = Juego::query()->where('titulo', 'Super Smash Bros. Ultimate')->firstOrFail();

        $this->assertSame(
            ['PC', 'PlayStation 5', 'Xbox Series'],
            $valorant->plataformas()->orderBy('nombre')->pluck('nombre')->all(),
        );
        $this->assertSame(['Nintendo Switch'], $smash->plataformas()->pluck('nombre')->all());
    }

    public function test_guest_comment_is_saved_after_login(): void
    {
        $this->artisan('db:seed')->assertSuccessful();

        $noticia = noticias::query()->whereNull('team_id')->where('es_oficial', true)->firstOrFail();
        $user = User::query()->firstOrFail();

        $this->post(route('official-news.comments.store', $noticia), [
            'contenido' => 'Comentario escrito antes de iniciar sesión.',
        ])->assertRedirect(route('register'));

        $this->actingAs($user)->get('/')->assertOk();

        $this->assertDatabaseHas('noticias_comentarios', [
            'noticia_id' => $noticia->id,
            'user_id' => $user->id,
            'contenido' => 'Comentario escrito antes de iniciar sesión.',
        ]);
    }
}
