import codecs

content = """<?php

namespace App\\Models;

use Illuminate\\Database\\Eloquent\\Model;

class Project extends Model
{
    protected $fillable = [
        'user_id',
        'title',
        'description',
        'project_type',
        'is_public',
        'blocks_data'
    ];
}
"""

with codecs.open('backend/app/Models/Project.php', 'w', 'utf-8') as f:
    f.write(content)

print("Rewrote Project.php")
