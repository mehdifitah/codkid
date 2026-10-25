<?php

namespace App\Models;

// use Illuminate\Contracts\Auth\MustVerifyEmail;
use Database\Factories\UserFactory;
use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Foundation\Auth\User as Authenticatable;
use Illuminate\Notifications\Notifiable;
use Laravel\Sanctum\HasApiTokens;

class User extends Authenticatable
{
    /** @use HasFactory<UserFactory> */
    use HasApiTokens, HasFactory, Notifiable;

    /**
     * The attributes that are mass assignable.
     *
     * @var list<string>
     */
    protected $fillable = [
        'name',
        'email',
        'password',
        'role',
        'age_group',
        'is_demo',
    ];

    /**
     * The attributes that should be hidden for serialization.
     *
     * @var list<string>
     */
    protected $hidden = [
        'password',
        'remember_token',
    ];

    /**
     * Centralized normalization for learner age group.
     * Maps variations to authoritative 'kid' and 'teen'.
     * Returns null if missing or invalid.
     */
    public static function normalizeAgeGroup(?string $value): ?string
    {
        if ($value === null) {
            return null;
        }
        $lower = strtolower(trim((string) $value));
        if (in_array($lower, ['kid', 'kids'])) {
            return 'kid';
        }
        if (in_array($lower, ['teen', 'teens'])) {
            return 'teen';
        }
        return null;
    }

    /**
     * Accessor for age_group.
     */
    public function getAgeGroupAttribute($value): ?string
    {
        return self::normalizeAgeGroup($value);
    }

    /**
     * Mutator for age_group.
     */
    public function setAgeGroupAttribute($value): void
    {
        $this->attributes['age_group'] = self::normalizeAgeGroup($value);
    }

    /**
     * Get the attributes that should be cast.
     *
     * @return array<string, string>
     */
    protected function casts(): array
    {
        return [
            'email_verified_at' => 'datetime',
            'password' => 'hashed',
            'is_demo' => 'boolean',
        ];
    }

    /**
     * Determine if this user is a presentation demo account.
     */
    public function isDemo(): bool
    {
        return (bool) ($this->is_demo ?? false) || strtolower((string) $this->email) === 'demo.kid@codekid.test';
    }
}
