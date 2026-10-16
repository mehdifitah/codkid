<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;
use Illuminate\Support\Facades\DB;

return new class extends Migration
{
    /**
     * Run the migrations.
     */
    public function up(): void
    {
        if (DB::getDriverName() === 'mysql') {
            DB::statement("ALTER TABLE users MODIFY COLUMN age_group VARCHAR(20) NULL DEFAULT NULL");
            DB::statement("ALTER TABLE lessons MODIFY COLUMN age_group VARCHAR(20) NULL DEFAULT NULL");
        }

        // Normalize existing teen accounts that were misclassified due to mass-assignment
        DB::table('users')->where('email', 'like', '%teen%')->update(['age_group' => 'teen']);

        // Normalize other users with 'kids' to authoritative 'kid'
        DB::table('users')->where('age_group', 'kids')->update(['age_group' => 'kid']);

        // Normalize lessons
        DB::table('lessons')->where('age_group', 'kids')->update(['age_group' => 'kid']);
        DB::table('lessons')->where('age_group', 'teens')->update(['age_group' => 'teen']);
    }

    /**
     * Reverse the migrations.
     */
    public function down(): void
    {
        if (DB::getDriverName() === 'mysql') {
            DB::statement("ALTER TABLE users MODIFY COLUMN age_group ENUM('kids', 'teen') DEFAULT 'kids'");
        }
    }
};
