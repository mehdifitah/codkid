<?php

namespace Tests\Feature;

use Tests\TestCase;
use App\Models\User;
use App\Models\Lesson;
use App\Models\Level;
use Illuminate\Support\Facades\Hash;
use Illuminate\Support\Facades\DB;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Laravel\Sanctum\Sanctum;

class AgeGroupTest extends TestCase
{
    use RefreshDatabase;

    public function test_kid_registration_persists_kid_and_returns_kid(): void
    {
        $email = 'test_kid_' . uniqid() . '@codekid.test';
        $response = $this->postJson('/api/register', [
            'name' => 'Kid Tester',
            'email' => $email,
            'password' => 'KidTester2026!Passphrase',
            'password_confirmation' => 'KidTester2026!Passphrase',
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        $response->assertStatus(201);
        $response->assertJsonPath('user.age_group', 'kid');

        $this->assertDatabaseHas('users', [
            'email' => $email,
            'age_group' => 'kid',
        ]);
    }

    public function test_teen_registration_persists_teen_and_returns_teen(): void
    {
        $email = 'test_teen_' . uniqid() . '@codekid.test';
        $response = $this->postJson('/api/register', [
            'name' => 'Teen Tester',
            'email' => $email,
            'password' => 'TeenTester2026!Passphrase',
            'password_confirmation' => 'TeenTester2026!Passphrase',
            'role' => 'student',
            'age_group' => 'teen',
        ]);

        $response->assertStatus(201);
        $response->assertJsonPath('user.age_group', 'teen');

        $this->assertDatabaseHas('users', [
            'email' => $email,
            'age_group' => 'teen',
        ]);
    }

    public function test_login_returns_correct_age_group_for_kid_and_teen(): void
    {
        $kidEmail = 'login_kid_' . uniqid() . '@codekid.test';
        User::create([
            'name' => 'Kid Loginner',
            'email' => $kidEmail,
            'password' => Hash::make('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        $teenEmail = 'login_teen_' . uniqid() . '@codekid.test';
        User::create([
            'name' => 'Teen Loginner',
            'email' => $teenEmail,
            'password' => Hash::make('password123'),
            'role' => 'student',
            'age_group' => 'teen',
        ]);

        // Login as Kid
        $kidRes = $this->postJson('/api/login', [
            'email' => $kidEmail,
            'password' => 'password123',
        ]);
        $kidRes->assertStatus(200);
        $kidRes->assertJsonPath('user.age_group', 'kid');

        // Login as Teen
        $teenRes = $this->postJson('/api/login', [
            'email' => $teenEmail,
            'password' => 'password123',
        ]);
        $teenRes->assertStatus(200);
        $teenRes->assertJsonPath('user.age_group', 'teen');
    }

    public function test_authenticated_user_endpoints_return_correct_age_group(): void
    {
        $teen = User::create([
            'name' => 'Teen Authenticated',
            'email' => 'auth_teen_' . uniqid() . '@codekid.test',
            'password' => Hash::make('password123'),
            'role' => 'student',
            'age_group' => 'teen',
        ]);

        $token = $teen->createToken('test')->plainTextToken;

        // /api/me
        $meRes = $this->withHeader('Authorization', 'Bearer ' . $token)->getJson('/api/me');
        $meRes->assertStatus(200);
        $meRes->assertJsonPath('age_group', 'teen');

        // /api/user
        $userRes = $this->withHeader('Authorization', 'Bearer ' . $token)->getJson('/api/user');
        $userRes->assertStatus(200);
        $userRes->assertJsonPath('age_group', 'teen');
    }

    public function test_learning_path_filters_by_student_age_group(): void
    {
        $kidLevel = Level::create([
            'name' => 'Kid Test Level',
            'description' => 'Test description',
            'difficulty' => 'easy',
            'order' => 1,
            'is_active' => true,
            'age_group' => 'kid',
        ]);

        $teenLevel = Level::create([
            'name' => 'Teen Test Level',
            'description' => 'Test description',
            'difficulty' => 'easy',
            'order' => 1,
            'is_active' => true,
            'age_group' => 'teen',
        ]);

        Lesson::create([
            'level_id' => $kidLevel->id,
            'title' => 'Kid Lesson',
            'description' => 'For kids',
            'order' => 1,
            'age_group' => 'kid',
        ]);

        Lesson::create([
            'level_id' => $teenLevel->id,
            'title' => 'Teen Lesson',
            'description' => 'For teens',
            'order' => 1,
            'age_group' => 'teen',
        ]);

        $kid = User::create([
            'name' => 'Kid Learner',
            'email' => 'kid_learn_' . uniqid() . '@codekid.test',
            'password' => Hash::make('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        $teen = User::create([
            'name' => 'Teen Learner',
            'email' => 'teen_learn_' . uniqid() . '@codekid.test',
            'password' => Hash::make('password123'),
            'role' => 'student',
            'age_group' => 'teen',
        ]);

        Sanctum::actingAs($kid, ['*']);
        $kidLevels = $this->getJson('/api/levels');
        $kidLevels->assertStatus(200);
        $this->assertCount(1, $kidLevels->json());
        $this->assertEquals('Kid Test Level', $kidLevels->json()[0]['name']);
        $this->assertCount(1, $kidLevels->json()[0]['lessons']);
        $this->assertEquals('Kid Lesson', $kidLevels->json()[0]['lessons'][0]['title']);
        $this->assertEquals('kid', $kidLevels->json()[0]['lessons'][0]['age_group']);

        Sanctum::actingAs($teen, ['*']);
        $teenLevels = $this->getJson('/api/levels');
        $teenLevels->assertStatus(200);
        $this->assertCount(1, $teenLevels->json());
        $this->assertEquals('Teen Test Level', $teenLevels->json()[0]['name']);
        $this->assertCount(1, $teenLevels->json()[0]['lessons']);
        $this->assertEquals('Teen Lesson', $teenLevels->json()[0]['lessons'][0]['title']);
        $this->assertEquals('teen', $teenLevels->json()[0]['lessons'][0]['age_group']);
    }

    public function test_student_cannot_access_unauthorized_age_group_lesson(): void
    {
        $level = Level::create([
            'name' => 'Test Level 2',
            'description' => 'Test description',
            'difficulty' => 'easy',
            'order' => 1,
            'is_active' => true,
            'age_group' => 'teen',
        ]);

        $teenLesson = Lesson::create([
            'level_id' => $level->id,
            'title' => 'Teen Only Lesson',
            'description' => 'For teens only',
            'order' => 1,
            'age_group' => 'teen',
        ]);

        $kid = User::create([
            'name' => 'Kid Guard',
            'email' => 'kid_guard_' . uniqid() . '@codekid.test',
            'password' => Hash::make('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        Sanctum::actingAs($kid, ['*']);
        $res = $this->getJson('/api/lessons/' . $teenLesson->id);
        $res->assertStatus(403);
    }

    public function test_student_cannot_access_unauthorized_age_group_level(): void
    {
        $teenLevel = Level::create([
            'name' => 'Teen Exclusive Level',
            'description' => 'For teens',
            'difficulty' => 'hard',
            'order' => 1,
            'is_active' => true,
            'age_group' => 'teen',
        ]);

        $kid = User::create([
            'name' => 'Kid Guard 2',
            'email' => 'kid_guard2_' . uniqid() . '@codekid.test',
            'password' => Hash::make('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        Sanctum::actingAs($kid, ['*']);
        $res = $this->getJson('/api/levels/' . $teenLevel->id);
        $res->assertStatus(403);
    }
}
