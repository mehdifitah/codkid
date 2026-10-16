<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Project extends Model
{
    protected $fillable = [
        'user_id',
        'title',
        'description',
        'project_type',
        'is_public'
    ];

    public function user()
    {
        return $this->belongsTo(User::class);
    }
}
