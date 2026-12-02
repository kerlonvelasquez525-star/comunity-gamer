<?php

namespace App\Policies;

use App\Models\Amistad;
use App\Models\User;

class AmistadPolicy
{
    public function update(User $user, Amistad $item): bool
    {
        return $item->amigo_id === $user->id && $item->estado === 'pendiente';
    }

    public function delete(User $user, Amistad $item): bool
    {
        return $this->update($user, $item);
    }
}
