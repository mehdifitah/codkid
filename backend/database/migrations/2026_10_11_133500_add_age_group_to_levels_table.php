<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        if (!Schema::hasColumn('levels', 'age_group')) {
            Schema::table('levels', function (Blueprint $table) {
                $table->string('age_group', 20)->default('kid')->after('difficulty');
            });
        }
    }

    public function down(): void
    {
        if (Schema::hasColumn('levels', 'age_group')) {
            Schema::table('levels', function (Blueprint $table) {
                $table->dropColumn('age_group');
            });
        }
    }
};
