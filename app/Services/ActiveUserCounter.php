<?php

namespace App\Services;

use Illuminate\Database\Query\Builder;
use Illuminate\Support\Facades\DB;

class ActiveUserCounter
{
    public function count(): int
    {
        return (int) DB::query()->fromSub($this->activeSessionsByUser(), 'active_sessions')->count();
    }

    public function activeSessionsByUser(): Builder
    {
        $cutoff = now()->subMinutes((int) config('session.lifetime', 120))->timestamp;

        return DB::table(config('session.table', 'sessions'))
            ->select('user_id')
            ->selectRaw('MAX(last_activity) as last_activity')
            ->whereNotNull('user_id')
            ->where('last_activity', '>=', $cutoff)
            ->groupBy('user_id');
    }
}
