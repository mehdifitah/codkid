<?php

namespace Tests\Feature;

use Tests\TestCase;
use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Laravel\Sanctum\Sanctum;

class LegacyTeacherAccountsTest extends TestCase
{
    use RefreshDatabase;

    protected User $teacher;

    protected function setUp(): void
    {
        parent::setUp();

        // Create a user with the legacy 'teacher' role
        $this->teacher = User::factory()->create([
            'name' => 'Legacy Teacher Account',
            'email' => 'legacy_teacher_' . uniqid() . '@codekid.test',
            'role' => 'teacher',
            'password' => bcrypt('TeacherSecure2026!'),
        ]);
    }

    /**
     * Test that a legacy teacher account cannot access admin stats.
     */
    public function test_legacy_teacher_cannot_access_admin_stats(): void
    {
        Sanctum::actingAs($this->teacher);

        $response = $this->getJson('/api/admin/stats');
        $response->assertStatus(403);
    }

    /**
     * Test that a legacy teacher account cannot access admin user list.
     */
    public function test_legacy_teacher_cannot_access_admin_users(): void
    {
        Sanctum::actingAs($this->teacher);

        $response = $this->getJson('/api/admin/users');
        $response->assertStatus(403);
    }

    /**
     * Test that a legacy teacher account cannot create users via admin API.
     */
    public function test_legacy_teacher_cannot_store_admin_users(): void
    {
        Sanctum::actingAs($this->teacher);

        $response = $this->postJson('/api/admin/users', [
            'name' => 'Unauthorized User',
            'email' => 'unauth@codekid.test',
            'password' => 'Password123!',
            'role' => 'admin',
        ]);
        $response->assertStatus(403);
    }

    /**
     * Test that a legacy teacher account cannot access admin learning journeys.
     */
    public function test_legacy_teacher_cannot_access_admin_journeys(): void
    {
        Sanctum::actingAs($this->teacher);

        $response = $this->getJson('/api/admin/journeys');
        $response->assertStatus(403);
    }

    /**
     * Test that a legacy teacher account cannot access admin certificates.
     */
    public function test_legacy_teacher_cannot_access_admin_certificates(): void
    {
        Sanctum::actingAs($this->teacher);

        $response = $this->getJson('/api/admin/certificates');
        $response->assertStatus(403);
    }

    /**
     * Test that retired teacher endpoints return 403 Forbidden for teacher accounts.
     */
    public function test_legacy_teacher_cannot_access_retired_teacher_students_endpoint(): void
    {
        Sanctum::actingAs($this->teacher);

        $response = $this->getJson('/api/teacher/students');
        $response->assertStatus(403);
    }

    /**
     * Test that retired teacher details endpoint returns 403 Forbidden.
     */
    public function test_legacy_teacher_cannot_access_retired_teacher_student_details_endpoint(): void
    {
        Sanctum::actingAs($this->teacher);

        $response = $this->getJson('/api/teacher/students/1');
        $response->assertStatus(403);
    }

    /**
     * Test that legacy teacher cannot access another student's private project.
     */
    public function test_legacy_teacher_cannot_access_another_students_project(): void
    {
        $student = User::factory()->create([
            'name' => 'Real Student',
            'email' => 'student_' . uniqid() . '@codekid.test',
            'role' => 'student',
            'age_group' => 'kid',
        ]);
        $project = \App\Models\Project::create([
            'user_id' => $student->id,
            'title' => 'Student Private Project',
            'project_type' => 'free',
            'blocks_data' => '{"blocks":{}}',
        ]);

        Sanctum::actingAs($this->teacher);
        $response = $this->getJson('/api/projects/' . $project->id);
        $response->assertStatus(404);
    }

    /**
     * Test that legacy teacher cannot update another student's project.
     */
    public function test_legacy_teacher_cannot_update_another_students_project(): void
    {
        $student = User::factory()->create([
            'name' => 'Real Student 2',
            'email' => 'student2_' . uniqid() . '@codekid.test',
            'role' => 'student',
            'age_group' => 'kid',
        ]);
        $project = \App\Models\Project::create([
            'user_id' => $student->id,
            'title' => 'Student Private Project 2',
            'project_type' => 'free',
            'blocks_data' => '{"blocks":{}}',
        ]);

        Sanctum::actingAs($this->teacher);
        $response = $this->putJson('/api/projects/' . $project->id, [
            'title' => 'Tampered Title',
        ]);
        $response->assertStatus(404);
    }

    /**
     * Test that legacy teacher cannot complete lessons or alter student progress.
     */
    public function test_legacy_teacher_cannot_complete_lessons(): void
    {
        Sanctum::actingAs($this->teacher);
        $response = $this->postJson('/api/lessons/1/complete', []);
        $response->assertStatus(403);
    }
}
