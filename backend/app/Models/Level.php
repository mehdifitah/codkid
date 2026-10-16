<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Model;

class Level extends Model
{
    protected $guarded = [];

    public function lessons()
    {
        return $this->hasMany(Lesson::class);
    }

    public function challenges()
    {
        return $this->hasMany(Challenge::class);
    }

    public function getAgeGroupAttribute($value): ?string
    {
        return User::normalizeAgeGroup($value);
    }

    public function setAgeGroupAttribute($value): void
    {
        $this->attributes['age_group'] = User::normalizeAgeGroup($value);
    }
}
