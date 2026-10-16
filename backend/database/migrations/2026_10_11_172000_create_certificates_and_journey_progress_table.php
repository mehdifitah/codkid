<?php

use Illuminate\Database\Migrations\Migration;
use Illuminate\Database\Schema\Blueprint;
use Illuminate\Support\Facades\Schema;

return new class extends Migration
{
    public function up(): void
    {
        Schema::create('certificates', function (Blueprint $table) {
            $table->id();
            $table->string('certificate_id')->unique();
            $table->string('verification_token')->unique();
            $table->foreignId('user_id')->constrained()->cascadeOnDelete();
            $table->string('student_name');
            $table->string('learning_path'); // 'kid' or 'teen'
            $table->string('path_title');
            $table->timestamp('issued_at');
            $table->string('status')->default('active'); // 'active' or 'revoked'
            $table->text('revoked_reason')->nullable();
            $table->timestamp('revoked_at')->nullable();
            $table->json('metadata')->nullable();
            $table->timestamps();

            $table->unique(['user_id', 'learning_path']);
        });

        Schema::table('progress', function (Blueprint $table) {
            if (!Schema::hasColumn('progress', 'completed_level_ids')) {
                $table->json('completed_level_ids')->nullable()->after('completed_lesson_ids');
            }
            if (!Schema::hasColumn('progress', 'journey_completed')) {
                $table->boolean('journey_completed')->default(false)->after('completed_level_ids');
            }
            if (!Schema::hasColumn('progress', 'journey_completed_at')) {
                $table->timestamp('journey_completed_at')->nullable()->after('journey_completed');
            }
        });
    }

    public function down(): void
    {
        Schema::dropIfExists('certificates');
        Schema::table('progress', function (Blueprint $table) {
            $table->dropColumn(['completed_level_ids', 'journey_completed', 'journey_completed_at']);
        });
    }
};
