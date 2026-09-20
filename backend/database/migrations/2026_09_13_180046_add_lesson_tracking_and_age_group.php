<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::table('lessons', function (Blueprint $table) {
            $table->string('age_group')->default('kids'); // 'kids' or 'teen'
        });
        
        Schema::table('progress', function (Blueprint $table) {
            $table->json('completed_lesson_ids')->nullable();
        });
    }

    public function down(): void
    {
        Schema::table('lessons', function (Blueprint $table) {
            $table->dropColumn('age_group');
        });
        Schema::table('progress', function (Blueprint $table) {
            $table->dropColumn('completed_lesson_ids');
        });
    }
};
