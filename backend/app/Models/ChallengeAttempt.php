<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class ChallengeAttempt extends Model
{
    protected $fillable = [
        'user_id',
        'challenge_id',
        'submitted_solution',
        'blocks_used',
        'execution_steps',
        'success',
        'score',
        'execution_result',
    ];
}
