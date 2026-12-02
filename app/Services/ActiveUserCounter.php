<?php

namespace App\Services;

use Illuminate\Support\Facades\DB;

class ActiveUserCounter
{
    public function count(): int
    {
        $cutoff = now()->subMinutes((int) config('session.lifetime', 120))->timestamp;

        return (int) DB::table(config('session.table', 'sessions'))
            ->whereNotNull('user_id')
            ->where('last_activity', '>=', $cutoff)
            ->distinct('user_id')
            ->count('user_id');
    }
}
