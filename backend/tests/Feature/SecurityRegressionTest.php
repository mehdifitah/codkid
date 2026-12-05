<?php

namespace Tests\Feature;

use Tests\TestCase;
use App\Models\User;
use App\Models\Level;
use App\Models\Lesson;
use App\Models\Project;
use App\Models\Certificate;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Laravel\Sanctum\Sanctum;
use Illuminate\Support\Facades\DB;

class SecurityRegressionTest extends TestCase
{
    use RefreshDatabase;

    protected function createInteractiveLesson(Level $level, string $ageGroup = 'kid'): Lesson
    {
        $content = [
            [
                'type' => 'text',
                'badge' => 'LEARN',
                'title' => 'Learn Basics',
                'body' => 'Instructional text',
            ],
            [
                'type' => 'interactive',
                'interactiveType' => 'think',
                'badge' => 'THINK',
                'question' => 'Does a robot need commands?',
                'options' => ['No', 'Yes, it needs instructions'],
                'correct' => 1,
            ],
            [
                'type' => 'interactive',
                'interactiveType' => 'try',
                'badge' => 'TRY',
                'title' => 'Guide Robo',
                'goal' => 'Move 2 steps to target',
                'allowedBlocks' => ['codekid_move'],
                'world' => [
                    'width' => 3,
                    'height' => 1,
                    'playerStart' => ['x' => 0, 'y' => 0],
                    'playerStartDirection' => 'EAST',
                    'target' => ['x' => 2, 'y' => 0],
                    'obstacles' => [],
                ],
            ],
        ];

        return Lesson::create([
            'level_id' => $level->id,
            'title' => "Interactive {$ageGroup} Lesson {$level->order}",
            'description' => 'Test interactive lesson',
            'order' => 1,
            'age_group' => $ageGroup,
            'content' => json_encode($content),
        ]);
    }

    /**
     * SEC-01 — Student registration
     */
    public function test_sec_01_student_registration(): void
    {
        $email = 'sec01_student_' . uniqid() . '@codekid.test';
        $res = $this->postJson('/api/register', [
            'name' => 'Valid Student',
            'email' => $email,
            'password' => 'KidPassphrase2026!',
            'password_confirmation' => 'KidPassphrase2026!',
            'age_group' => 'kid',
        ]);

        $res->assertStatus(201);
        $res->assertJsonPath('user.role', 'student');
        $res->assertJsonPath('user.age_group', 'kid');

        $this->assertDatabaseHas('users', [
            'email' => $email,
            'role' => 'student',
            'age_group' => 'kid',
        ]);
    }

    /**
     * SEC-02 — Administrator self-registration
     */
    public function test_sec_02_administrator_self_registration(): void
    {
        $email = 'sec02_hacker_' . uniqid() . '@codekid.test';
        $res = $this->postJson('/api/register', [
            'name' => 'Privilege Escalator',
            'email' => $email,
            'password' => 'secret123',
            'role' => 'admin',
            'age_group' => 'teen',
        ]);

        $res->assertStatus(422);
        $this->assertDatabaseMissing('users', [
            'email' => $email,
        ]);
    }

    /**
     * SEC-03 — Teacher self-registration
     */
    public function test_sec_03_teacher_self_registration(): void
    {
        $email = 'sec03_teacher_' . uniqid() . '@codekid.test';
        $res = $this->postJson('/api/register', [
            'name' => 'Legacy Teacher Attempt',
            'email' => $email,
            'password' => 'secret123',
            'role' => 'teacher',
            'age_group' => 'kid',
        ]);

        $res->assertStatus(422);
        $this->assertDatabaseMissing('users', [
            'email' => $email,
        ]);
    }

    /**
     * SEC-04 — Unauthenticated API access
     */
    public function test_sec_04_unauthenticated_api_access(): void
    {
        $resMe = $this->getJson('/api/me');
        $resMe->assertStatus(401);

        $resProjects = $this->getJson('/api/projects');
        $resProjects->assertStatus(401);

        $resJourney = $this->getJson('/api/journey');
        $resJourney->assertStatus(401);
    }

    /**
     * SEC-05 — Student accessing Administrator endpoint
     */
    public function test_sec_05_student_accessing_administrator_endpoint(): void
    {
        $student = User::create([
            'name' => 'Student Alice',
            'email' => 'alice_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        Sanctum::actingAs($student);

        $this->getJson('/api/admin/users')->assertStatus(403);
        $this->getJson('/api/admin/stats')->assertStatus(403);
        $this->postJson('/api/admin/users', [
            'name' => 'Fake User',
            'email' => 'fake@test.com',
            'password' => 'password123',
            'role' => 'admin',
            'age_group' => 'teen',
        ])->assertStatus(403);
    }

    /**
     * SEC-06 — Legacy Teacher access
     */
    public function test_sec_06_legacy_teacher_access(): void
    {
        $teacher = User::create([
            'name' => 'Teacher Old',
            'email' => 'teacher_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'teacher',
            'age_group' => 'teen',
        ]);

        Sanctum::actingAs($teacher);

        $res = $this->getJson('/api/teacher/students');
        $res->assertStatus(403);

        $resDetails = $this->getJson('/api/teacher/students/1');
        $resDetails->assertStatus(403);
    }

    /**
     * SEC-07 — Cross-account project access
     */
    public function test_sec_07_cross_account_project_access(): void
    {
        $studentA = User::create([
            'name' => 'Student A',
            'email' => 'student_a_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        $studentB = User::create([
            'name' => 'Student B',
            'email' => 'student_b_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        $projectA = Project::create([
            'user_id' => $studentA->id,
            'title' => 'Secret Project A',
            'description' => 'Top secret',
            'project_type' => 'maze',
            'is_public' => false,
        ]);

        Sanctum::actingAs($studentB);

        // Student B attempts to read Student A's project
        $this->getJson("/api/projects/{$projectA->id}")->assertStatus(404);

        // Student B attempts to update Student A's project
        $this->putJson("/api/projects/{$projectA->id}", [
            'title' => 'Defaced Title',
        ])->assertStatus(404);

        // Student B attempts to delete Student A's project
        $this->deleteJson("/api/projects/{$projectA->id}")->assertStatus(404);

        // Verify project is intact
        $this->assertDatabaseHas('projects', [
            'id' => $projectA->id,
            'title' => 'Secret Project A',
        ]);
    }

    /**
     * SEC-08 — Cross-account progress access
     */
    public function test_sec_08_cross_account_progress_access(): void
    {
        $studentA = User::create([
            'name' => 'Student A',
            'email' => 'student_a8_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        $studentB = User::create([
            'name' => 'Student B',
            'email' => 'student_b8_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        // Student A has 50 XP
        DB::table('progress')->insert([
            'user_id' => $studentA->id,
            'xp' => 50,
            'completed_lessons' => 1,
            'completed_challenges' => 0,
            'created_at' => now(),
            'updated_at' => now(),
        ]);

        Sanctum::actingAs($studentB);
        $res = $this->getJson('/api/progress');
        $res->assertStatus(200);

        // Student B's progress is their own (XP 0 or null), never Student A's
        $this->assertNotEquals(50, $res->json('progress.xp'));
    }

    /**
     * SEC-09 — Cross-account certificate access
     */
    public function test_sec_09_cross_account_certificate_access(): void
    {
        $studentA = User::create([
            'name' => 'Student A',
            'email' => 'student_a9_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        $studentB = User::create([
            'name' => 'Student B',
            'email' => 'student_b9_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        $certA = Certificate::create([
            'certificate_id' => 'CK-KID-2026-TEST01',
            'verification_token' => 'token-uuid-1234',
            'user_id' => $studentA->id,
            'student_name' => $studentA->name,
            'learning_path' => 'kid',
            'path_title' => 'Kid Track',
            'issued_at' => now(),
            'status' => 'active',
            'metadata' => [],
        ]);

        Sanctum::actingAs($studentB);

        // Student B cannot download Student A's certificate PDF
        $res = $this->get("/api/certificates/{$certA->id}/download");
        $res->assertStatus(403);
    }

    /**
     * SEC-10 — Legitimate completion
     */
    public function test_sec_10_legitimate_completion(): void
    {
        $lvl = Level::create([
            'name' => 'Kid Level 1',
            'description' => 'First level',
            'order' => 1,
            'age_group' => 'kid',
            'difficulty' => 'easy',
        ]);

        $lesson = $this->createInteractiveLesson($lvl, 'kid');

        $student = User::create([
            'name' => 'Legit Learner',
            'email' => 'legit_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        Sanctum::actingAs($student);

        $res = $this->postJson("/api/lessons/{$lesson->id}/complete", [
            'think_answer' => 1,
            'try_commands' => [
                ['type' => 'MOVE'],
                ['type' => 'MOVE'],
            ],
        ]);

        $res->assertStatus(200);
        $res->assertJsonPath('newly_completed', true);

        $progress = DB::table('progress')->where('user_id', $student->id)->first();
        $this->assertEquals(1, $progress->completed_lessons);
        $this->assertEquals(10, $progress->xp);
    }

    /**
     * SEC-11 — Forged completion
     */
    public function test_sec_11_forged_completion(): void
    {
        $lvl = Level::create([
            'name' => 'Kid Level 1',
            'description' => 'First level',
            'order' => 1,
            'age_group' => 'kid',
            'difficulty' => 'easy',
        ]);

        $lesson = $this->createInteractiveLesson($lvl, 'kid');

        $student = User::create([
            'name' => 'Cheater Student',
            'email' => 'cheater_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        Sanctum::actingAs($student);

        // Case A: Empty payload
        $resEmpty = $this->postJson("/api/lessons/{$lesson->id}/complete", []);
        $resEmpty->assertStatus(422);

        // Case B: Incorrect try commands (fails to reach target)
        $resWrongCode = $this->postJson("/api/lessons/{$lesson->id}/complete", [
            'think_answer' => 1,
            'try_commands' => [
                ['type' => 'MOVE'], // only 1 move, target needs 2 moves
            ],
        ]);
        $resWrongCode->assertStatus(422);

        // Case C: Incorrect quiz answer
        $resWrongQuiz = $this->postJson("/api/lessons/{$lesson->id}/complete", [
            'think_answer' => 0, // incorrect choice
            'try_commands' => [
                ['type' => 'MOVE'],
                ['type' => 'MOVE'],
            ],
        ]);
        $resWrongQuiz->assertStatus(422);

        // Verify no completion recorded
        $progress = DB::table('progress')->where('user_id', $student->id)->first();
        $this->assertTrue(!$progress || $progress->completed_lessons === 0);
    }

    /**
     * SEC-12 — Fabricated success field
     */
    public function test_sec_12_fabricated_success_field(): void
    {
        $lvl = Level::create([
            'name' => 'Kid Level 1',
            'description' => 'First level',
            'order' => 1,
            'age_group' => 'kid',
            'difficulty' => 'easy',
        ]);

        $lesson = $this->createInteractiveLesson($lvl, 'kid');

        $student = User::create([
            'name' => 'Fabricator Student',
            'email' => 'fab_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        Sanctum::actingAs($student);

        // Sends fabricated claims without actual commands or quiz solution
        $res = $this->postJson("/api/lessons/{$lesson->id}/complete", [
            'success' => true,
            'completed' => true,
            'score' => 100,
            'verified' => true,
        ]);

        $res->assertStatus(422);

        $progress = DB::table('progress')->where('user_id', $student->id)->first();
        $this->assertTrue(!$progress || $progress->completed_lessons === 0);
    }

    /**
     * SEC-13 — Locked-level bypass
     */
    public function test_sec_13_locked_level_bypass(): void
    {
        $lvl1 = Level::create([
            'name' => 'Kid Level 1',
            'description' => 'Level 1',
            'order' => 1,
            'age_group' => 'kid',
            'difficulty' => 'easy',
        ]);
        $les1 = $this->createInteractiveLesson($lvl1, 'kid');

        $lvl2 = Level::create([
            'name' => 'Kid Level 2',
            'description' => 'Level 2',
            'order' => 2,
            'age_group' => 'kid',
            'difficulty' => 'easy',
        ]);
        $les2 = $this->createInteractiveLesson($lvl2, 'kid');

        $student = User::create([
            'name' => 'Bypasser',
            'email' => 'bypasser_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        Sanctum::actingAs($student);

        // Attempting to show or complete locked Level 2 directly
        $this->getJson("/api/levels/{$lvl2->id}")->assertStatus(403);
        $this->getJson("/api/lessons/{$les2->id}")->assertStatus(403);
        $this->postJson("/api/lessons/{$les2->id}/complete", [
            'think_answer' => 1,
            'try_commands' => [['type' => 'MOVE'], ['type' => 'MOVE']],
        ])->assertStatus(403);
    }

    /**
     * SEC-14 — Wrong age group
     */
    public function test_sec_14_wrong_age_group(): void
    {
        $lvlTeen = Level::create([
            'name' => 'Teen Level 1',
            'description' => 'Teen Track',
            'order' => 1,
            'age_group' => 'teen',
            'difficulty' => 'medium',
        ]);
        $lesTeen = $this->createInteractiveLesson($lvlTeen, 'teen');

        $kidStudent = User::create([
            'name' => 'Kid User',
            'email' => 'kid_user_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        Sanctum::actingAs($kidStudent);

        // Kid attempts to access Teen lesson
        $this->getJson("/api/lessons/{$lesTeen->id}")->assertStatus(403);

        // Kid attempts to complete Teen lesson
        $this->postJson("/api/lessons/{$lesTeen->id}/complete", [
            'think_answer' => 1,
            'try_commands' => [['type' => 'MOVE'], ['type' => 'MOVE']],
        ])->assertStatus(403);
    }

    /**
     * SEC-15 — Duplicate completion
     */
    public function test_sec_15_duplicate_completion(): void
    {
        $lvl = Level::create([
            'name' => 'Kid Level 1',
            'description' => 'First level',
            'order' => 1,
            'age_group' => 'kid',
            'difficulty' => 'easy',
        ]);
        $lesson = $this->createInteractiveLesson($lvl, 'kid');

        $student = User::create([
            'name' => 'Repeat Submitter',
            'email' => 'repeat_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        Sanctum::actingAs($student);

        // First submission
        $res1 = $this->postJson("/api/lessons/{$lesson->id}/complete", [
            'think_answer' => 1,
            'try_commands' => [['type' => 'MOVE'], ['type' => 'MOVE']],
        ]);
        $res1->assertStatus(200);
        $res1->assertJsonPath('newly_completed', true);

        $progress1 = DB::table('progress')->where('user_id', $student->id)->first();
        $this->assertEquals(10, $progress1->xp);
        $this->assertEquals(1, $progress1->completed_lessons);

        // Second submission of the same lesson
        $res2 = $this->postJson("/api/lessons/{$lesson->id}/complete", [
            'think_answer' => 1,
            'try_commands' => [['type' => 'MOVE'], ['type' => 'MOVE']],
        ]);
        $res2->assertStatus(200);
        $res2->assertJsonPath('newly_completed', false);

        // XP and completed_lessons must NOT double
        $progress2 = DB::table('progress')->where('user_id', $student->id)->first();
        $this->assertEquals(10, $progress2->xp);
        $this->assertEquals(1, $progress2->completed_lessons);
    }

    /**
     * SEC-16 — Unauthorized progress update
     */
    public function test_sec_16_unauthorized_progress_update(): void
    {
        $lvl = Level::create([
            'name' => 'Kid Level 1',
            'description' => 'First level',
            'order' => 1,
            'age_group' => 'kid',
            'difficulty' => 'easy',
        ]);
        $lesson = $this->createInteractiveLesson($lvl, 'kid');

        $victim = User::create([
            'name' => 'Victim Student',
            'email' => 'victim_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        $attacker = User::create([
            'name' => 'Attacker Student',
            'email' => 'attacker_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        Sanctum::actingAs($attacker);

        // Attacker injects victim's user_id in the payload
        $res = $this->postJson("/api/lessons/{$lesson->id}/complete", [
            'user_id' => $victim->id,
            'think_answer' => 1,
            'try_commands' => [['type' => 'MOVE'], ['type' => 'MOVE']],
        ]);
        $res->assertStatus(200);

        // Victim progress remains un-modified (0 completed lessons)
        $victimProgress = DB::table('progress')->where('user_id', $victim->id)->first();
        $this->assertTrue(!$victimProgress || $victimProgress->completed_lessons === 0);

        // Attacker progress updated
        $attackerProgress = DB::table('progress')->where('user_id', $attacker->id)->first();
        $this->assertEquals(1, $attackerProgress->completed_lessons);
    }

    /**
     * SEC-17 — Certificate eligibility
     */
    public function test_sec_17_certificate_eligibility(): void
    {
        // 12 kid levels
        for ($i = 1; $i <= 12; $i++) {
            $lvl = Level::create([
                'name' => "Kid Level {$i}",
                'description' => "Desc {$i}",
                'order' => $i,
                'age_group' => 'kid',
                'difficulty' => 'easy',
            ]);
            Lesson::create([
                'level_id' => $lvl->id,
                'title' => "Lesson {$i}",
                'order' => 1,
                'age_group' => 'kid',
            ]);
        }

        $student = User::create([
            'name' => 'Incomplete Learner',
            'email' => 'incomplete_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        Sanctum::actingAs($student);

        // Claiming certificate without completing all levels fails
        $res = $this->postJson('/api/certificates/claim');
        $res->assertStatus(422);

        $this->assertDatabaseMissing('certificates', [
            'user_id' => $student->id,
        ]);
    }

    /**
     * SEC-18 — Verify weak passwords are rejected
     */
    public function test_sec_18_verify_weak_passwords_are_rejected(): void
    {
        // Case A: Less than 12 characters
        $resShort = $this->postJson('/api/register', [
            'name' => 'Weak Student',
            'email' => 'short_' . uniqid() . '@codekid.test',
            'password' => 'Short123!',
            'password_confirmation' => 'Short123!',
            'age_group' => 'kid',
        ]);
        $resShort->assertStatus(422);
        $resShort->assertJsonValidationErrors('password');

        // Case B: Common or predictable password
        $resCommon = $this->postJson('/api/register', [
            'name' => 'Weak Student 2',
            'email' => 'common_' . uniqid() . '@codekid.test',
            'password' => 'password123456',
            'password_confirmation' => 'password123456',
            'age_group' => 'kid',
        ]);
        $resCommon->assertStatus(422);
        $resCommon->assertJsonValidationErrors('password');

        // Case C: Confirmation mismatch
        $resMismatch = $this->postJson('/api/register', [
            'name' => 'Weak Student 3',
            'email' => 'mismatch_' . uniqid() . '@codekid.test',
            'password' => 'SuperKidPassphrase2026!',
            'password_confirmation' => 'DifferentPassphrase999!',
            'age_group' => 'kid',
        ]);
        $resMismatch->assertStatus(422);
        $resMismatch->assertJsonValidationErrors('password');
    }

    /**
     * SEC-19 — Verify strong passwords are accepted
     */
    public function test_sec_19_verify_strong_passwords_are_accepted(): void
    {
        $email = 'strong_' . uniqid() . '@codekid.test';
        $res = $this->postJson('/api/register', [
            'name' => 'Strong Password Student',
            'email' => $email,
            'password' => 'SuperKidPassphrase2026!',
            'password_confirmation' => 'SuperKidPassphrase2026!',
            'age_group' => 'teen',
        ]);

        $res->assertStatus(201);
        $this->assertDatabaseHas('users', [
            'email' => $email,
            'role' => 'student',
        ]);
    }

    /**
     * SEC-20 — Verify passwords are securely hashed
     */
    public function test_sec_20_verify_passwords_are_securely_hashed(): void
    {
        $rawPassword = 'SuperSecretPassphrase2026!';
        $email = 'hash_check_' . uniqid() . '@codekid.test';

        $res = $this->postJson('/api/register', [
            'name' => 'Hash Checker',
            'email' => $email,
            'password' => $rawPassword,
            'password_confirmation' => $rawPassword,
            'age_group' => 'kid',
        ]);
        $res->assertStatus(201);

        $user = User::where('email', $email)->first();
        $this->assertNotNull($user);

        // Never stored in plaintext
        $this->assertNotEquals($rawPassword, $user->password);

        // Uses secure hashing (Bcrypt prefix $2y$)
        $this->assertStringStartsWith('$2y$', $user->password);

        // Password attribute is hidden in JSON serialization
        $json = $res->json();
        $this->assertArrayNotHasKey('password', $json['user']);

        // Check /api/me serialization
        Sanctum::actingAs($user);
        $meRes = $this->getJson('/api/me');
        $meRes->assertStatus(200);
        $this->assertArrayNotHasKey('password', $meRes->json());
    }

    /**
     * SEC-21 — Verify login throttling
     */
    public function test_sec_21_verify_login_throttling(): void
    {
        $email = 'throttle_' . uniqid() . '@codekid.test';
        User::create([
            'name' => 'Throttle Target',
            'email' => $email,
            'password' => \Illuminate\Support\Facades\Hash::make('CorrectPassword123!'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        // Attempt 5 incorrect logins (allowed threshold)
        for ($i = 0; $i < 5; $i++) {
            $res = $this->postJson('/api/login', [
                'email' => $email,
                'password' => 'WrongPassword999!',
            ]);
            $res->assertStatus(422);
        }

        // 6th attempt must be throttled with HTTP 429 Too Many Requests
        $resThrottled = $this->postJson('/api/login', [
            'email' => $email,
            'password' => 'WrongPassword999!',
        ]);
        $resThrottled->assertStatus(429);
        $this->assertStringContainsString('Too many login attempts', $resThrottled->json('message'));
    }

    /**
     * SEC-22 — Verify secure password-reset tokens
     */
    public function test_sec_22_verify_secure_password_reset_tokens(): void
    {
        $email = 'reset_user_' . uniqid() . '@codekid.test';
        $user = User::create([
            'name' => 'Reset Student',
            'email' => $email,
            'password' => \Illuminate\Support\Facades\Hash::make('OldPassword123!'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        $res = $this->postJson('/api/forgot-password', [
            'email' => $email,
        ]);
        $res->assertStatus(200);

        // Token must be stored in database
        $record = DB::table('password_reset_tokens')->where('email', $email)->first();
        $this->assertNotNull($record);

        // Stored token is securely hashed, not plaintext
        $this->assertStringStartsWith('$2y$', $record->token);

        // Non-existent email returns identical success message to prevent user enumeration
        $resUnknown = $this->postJson('/api/forgot-password', [
            'email' => 'nonexistent_' . uniqid() . '@unknown.test',
        ]);
        $resUnknown->assertStatus(200);
        $this->assertEquals($res->json('message'), $resUnknown->json('message'));
    }

    /**
     * SEC-23 — Reject expired or reused reset tokens
     */
    public function test_sec_23_reject_expired_or_reused_reset_tokens(): void
    {
        $email = 'reused_' . uniqid() . '@codekid.test';
        $user = User::create([
            'name' => 'Reuse Student',
            'email' => $email,
            'password' => \Illuminate\Support\Facades\Hash::make('OldPassword123!'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        $resForgot = $this->postJson('/api/forgot-password', ['email' => $email]);
        $token = $resForgot->json('test_token');
        $this->assertNotEmpty($token);

        // 1. Reset successfully
        $resReset1 = $this->postJson('/api/reset-password', [
            'token' => $token,
            'email' => $email,
            'password' => 'NewStrongPassword2026!',
            'password_confirmation' => 'NewStrongPassword2026!',
        ]);
        $resReset1->assertStatus(200);

        // 2. Reusing the same token must be rejected (single-use token deleted from DB)
        $resReset2 = $this->postJson('/api/reset-password', [
            'token' => $token,
            'email' => $email,
            'password' => 'AnotherPassword2026!',
            'password_confirmation' => 'AnotherPassword2026!',
        ]);
        $resReset2->assertStatus(422);

        // 3. Expired token rejection
        $expiredEmail = 'expired_' . uniqid() . '@codekid.test';
        User::create([
            'name' => 'Expired Student',
            'email' => $expiredEmail,
            'password' => \Illuminate\Support\Facades\Hash::make('OldPassword123!'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        $expiredPlainToken = 'expired-token-123456';
        DB::table('password_reset_tokens')->insert([
            'email' => $expiredEmail,
            'token' => \Illuminate\Support\Facades\Hash::make($expiredPlainToken),
            'created_at' => now()->subHours(2), // 2 hours old (expired)
        ]);

        $resExpired = $this->postJson('/api/reset-password', [
            'token' => $expiredPlainToken,
            'email' => $expiredEmail,
            'password' => 'NewStrongPassword2026!',
            'password_confirmation' => 'NewStrongPassword2026!',
        ]);
        $resExpired->assertStatus(422);
    }

    /**
     * SEC-24 — Verify session/token invalidation after reset
     */
    public function test_sec_24_verify_session_token_invalidation_after_reset(): void
    {
        $email = 'token_invalidation_' . uniqid() . '@codekid.test';
        $user = User::create([
            'name' => 'Token Invalidation Student',
            'email' => $email,
            'password' => \Illuminate\Support\Facades\Hash::make('InitialPassword123!'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        // Issue a Sanctum token before password reset
        $oldToken = $user->createToken('active_session')->plainTextToken;

        // Verify old token works before reset
        $resBefore = $this->withHeader('Authorization', "Bearer {$oldToken}")->getJson('/api/me');
        $resBefore->assertStatus(200);

        // Request reset and obtain reset token
        $resForgot = $this->postJson('/api/forgot-password', ['email' => $email]);
        $resetToken = $resForgot->json('test_token');

        // Execute password reset
        $resReset = $this->postJson('/api/reset-password', [
            'token' => $resetToken,
            'email' => $email,
            'password' => 'NewBrandPassphrase2026!',
            'password_confirmation' => 'NewBrandPassphrase2026!',
        ]);
        $resReset->assertStatus(200);

        // Verify in database that all tokens for user were revoked
        $this->assertEquals(0, DB::table('personal_access_tokens')->where('tokenable_id', $user->id)->count());

        // In PHPUnit testing, clear the in-memory guard cache across simulated HTTP requests
        \Illuminate\Support\Facades\Auth::forgetGuards();

        // Old Sanctum token must now be invalidated
        $resAfter = $this->withHeader('Authorization', "Bearer {$oldToken}")->getJson('/api/me');
        $resAfter->assertStatus(401);
    }

    /**
     * SEC-25 — Verify invalid input is rejected safely
     */
    public function test_sec_25_verify_invalid_input_is_rejected_safely(): void
    {
        // Malformed email
        $resBadEmail = $this->postJson('/api/register', [
            'name' => 'Bad Email',
            'email' => 'not-a-valid-email',
            'password' => 'KidPassphrase2026!',
            'password_confirmation' => 'KidPassphrase2026!',
            'age_group' => 'kid',
        ]);
        $resBadEmail->assertStatus(422);
        $resBadEmail->assertJsonValidationErrors('email');

        // Oversized name string (>255 chars)
        $resLongName = $this->postJson('/api/register', [
            'name' => str_repeat('A', 300),
            'email' => 'oversized_' . uniqid() . '@codekid.test',
            'password' => 'KidPassphrase2026!',
            'password_confirmation' => 'KidPassphrase2026!',
            'age_group' => 'kid',
        ]);
        $resLongName->assertStatus(422);
        $resLongName->assertJsonValidationErrors('name');

        // Invalid learner age group
        $resBadAge = $this->postJson('/api/register', [
            'name' => 'Bad Age',
            'email' => 'badage_' . uniqid() . '@codekid.test',
            'password' => 'KidPassphrase2026!',
            'password_confirmation' => 'KidPassphrase2026!',
            'age_group' => 'adult',
        ]);
        $resBadAge->assertStatus(422);
        $resBadAge->assertJsonValidationErrors('age_group');
    }

    /**
     * SEC-26 — Verify untrusted story/project text cannot execute scripts
     */
    public function test_sec_26_untrusted_story_project_text_cannot_execute_scripts(): void
    {
        $student = User::create([
            'name' => 'Script Tester',
            'email' => 'script_tester_' . uniqid() . '@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        Sanctum::actingAs($student);

        $xssTitle = '<script>alert("XSS")</script> My Project';
        $xssBlockData = json_encode([
            'speechMessage' => '<img src=x onerror=alert("XSS")>',
            'dialogue' => '<b>Bold Text</b>',
        ]);

        $resStore = $this->postJson('/api/projects', [
            'title' => $xssTitle,
            'description' => 'Test project for XSS safety',
            'project_type' => 'story',
        ]);
        $resStore->assertStatus(201);
        $projectId = $resStore->json('id');

        $resUpdate = $this->putJson("/api/projects/{$projectId}", [
            'blocks_data' => $xssBlockData,
        ]);
        $resUpdate->assertStatus(200);

        // Fetch back the project
        $resGet = $this->getJson("/api/projects/{$projectId}");
        $resGet->assertStatus(200);

        // Title and blocks_data are preserved safely as text strings
        $this->assertEquals($xssTitle, $resGet->json('title'));
        $this->assertEquals($xssBlockData, $resGet->json('blocks_data'));
    }

    /**
     * SEC-27 — Reject wrong passwords and unknown emails strictly against DB
     */
    public function test_sec_27_login_rejects_wrong_password_and_unknown_email(): void
    {
        $email = 'strict_auth_' . uniqid() . '@codekid.test';
        User::create([
            'name' => 'Strict Student',
            'email' => $email,
            'password' => \Illuminate\Support\Facades\Hash::make('StrongRealPassphrase2026!'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        // Wrong password for existing account
        $wrongPassRes = $this->postJson('/api/login', [
            'email' => $email,
            'password' => 'wrong-password',
        ]);
        $wrongPassRes->assertStatus(422);
        $this->assertArrayNotHasKey('token', $wrongPassRes->json());

        // Non-existent email
        $unknownEmailRes = $this->postJson('/api/login', [
            'email' => 'nonexistent_' . uniqid() . '@codekid.test',
            'password' => 'StrongRealPassphrase2026!',
        ]);
        $unknownEmailRes->assertStatus(422);
        $this->assertArrayNotHasKey('token', $unknownEmailRes->json());

        // Valid credentials succeed
        $validRes = $this->postJson('/api/login', [
            'email' => $email,
            'password' => 'StrongRealPassphrase2026!',
        ]);
        $validRes->assertStatus(200);
        $this->assertNotEmpty($validRes->json('token'));
    }

    /**
     * SEC-28 — Challenge attempts are simulated server-side and XP cannot be duplicated
     */
    public function test_sec_28_challenge_server_verification_and_no_duplicate_xp(): void
    {
        $lvl = Level::create([
            'name' => 'Kid Level 1',
            'description' => 'First level',
            'order' => 1,
            'age_group' => 'kid',
            'difficulty' => 'easy',
        ]);
        $challenge = \App\Models\Challenge::create([
            'level_id' => $lvl->id,
            'title' => 'Mission 1: First Commands',
            'description' => 'Move 3 tiles east.',
            'difficulty' => 'easy',
            'initial_world' => json_encode(['x' => 0, 'y' => 0, 'dir' => 'EAST']),
            'goal' => json_encode(['x' => 3, 'y' => 0]),
            'max_blocks' => 5,
            'allowed_blocks' => json_encode(['MOVE']),
        ]);

        $student = User::create([
            'name' => 'Challenge Tester',
            'email' => 'chal_' . uniqid() . '@codekid.test',
            'password' => bcrypt('StrongPassphrase2026!'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);
        DB::table('progress')->insert([
            'user_id' => $student->id,
            'xp' => 0,
            'completed_lessons' => 0,
            'completed_challenges' => 0,
            'created_at' => now(),
            'updated_at' => now(),
        ]);

        Sanctum::actingAs($student);

        // Forged success=true with non-solving commands must be rejected (422) and award 0 XP
        $forged = $this->postJson("/api/challenges/{$challenge->id}/attempts", [
            'blocks_used' => 1,
            'execution_steps' => 1,
            'success' => true,
            'score' => 100,
            'commands' => [['type' => 'MOVE']],
        ]);
        $forged->assertStatus(422);
        $this->assertEquals(0, DB::table('progress')->where('user_id', $student->id)->value('xp'));

        // Valid solution succeeds and awards +50 XP once
        $validPayload = [
            'blocks_used' => 3,
            'execution_steps' => 3,
            'success' => true,
            'score' => 100,
            'commands' => [['type' => 'MOVE'], ['type' => 'MOVE'], ['type' => 'MOVE']],
        ];
        $pass1 = $this->postJson("/api/challenges/{$challenge->id}/attempts", $validPayload);
        $pass1->assertStatus(201);
        $this->assertEquals(50, $pass1->json('xp_awarded'));
        $this->assertEquals(50, DB::table('progress')->where('user_id', $student->id)->value('xp'));

        // Resubmitting same solved challenge must NOT award duplicate XP
        $pass2 = $this->postJson("/api/challenges/{$challenge->id}/attempts", $validPayload);
        $pass2->assertStatus(201);
        $this->assertEquals(0, $pass2->json('xp_awarded'));
        $this->assertEquals(50, DB::table('progress')->where('user_id', $student->id)->value('xp'));
    }

    /**
     * SEC-29 — Code Games verify actual command execution server-side
     */
    public function test_sec_29_code_games_verify_commands_server_side(): void
    {
        $student = User::create([
            'name' => 'Game Tester',
            'email' => 'game_' . uniqid() . '@codekid.test',
            'password' => bcrypt('StrongPassphrase2026!'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);
        Sanctum::actingAs($student);

        // Cube Counter L1 (start 0 -> target 1): forged final_x with wrong commands must fail
        $this->postJson('/api/code-games/cube-counter/levels/1/complete', [
            'final_x' => 1,
            'command_count' => 1,
            'commands' => [['type' => 'DECREMENT']],
        ])->assertStatus(422);

        // Cube Counter L1 valid INCREMENT succeeds
        $this->postJson('/api/code-games/cube-counter/levels/1/complete', [
            'commands' => [['type' => 'INCREMENT']],
        ])->assertStatus(200);

        // Loop Runner L1 (3 moves east): wrong commands rejected, REPEAT(3){MOVE} accepted
        $this->postJson('/api/code-games/loop-runner/levels/1/complete', [
            'reached_target' => true,
            'items_collected' => 1,
            'commands' => [['type' => 'MOVE']],
        ])->assertStatus(422);

        $this->postJson('/api/code-games/loop-runner/levels/1/complete', [
            'commands' => [['type' => 'REPEAT', 'times' => 3, 'body' => [['type' => 'MOVE']]]],
        ])->assertStatus(200);

        // If Gate L1 (2 moves east): forged without reaching target fails, valid succeeds
        $this->postJson('/api/code-games/if-gate/levels/1/complete', [
            'reached_target' => true,
            'hit_trap' => false,
            'commands' => [['type' => 'TURN_LEFT']],
        ])->assertStatus(422);

        $this->postJson('/api/code-games/if-gate/levels/1/complete', [
            'commands' => [['type' => 'MOVE'], ['type' => 'MOVE']],
        ])->assertStatus(200);
    }

    /**
     * SEC-30 — Empty, invalid JSON, or empty-array lesson content cannot complete
     */
    public function test_sec_30_lesson_validation_rejects_empty_or_invalid_json_content(): void
    {
        $lvl = Level::create([
            'name' => 'Kid Level 1',
            'description' => 'First level',
            'order' => 1,
            'age_group' => 'kid',
            'difficulty' => 'easy',
        ]);
        $student = User::create([
            'name' => 'Lesson Validator',
            'email' => 'lv_' . uniqid() . '@codekid.test',
            'password' => bcrypt('StrongPassphrase2026!'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);
        Sanctum::actingAs($student);

        foreach (['', '{not-json', '[]'] as $badContent) {
            $lesson = Lesson::create([
                'level_id' => $lvl->id,
                'title' => 'Corrupted Lesson',
                'description' => 'Bad content',
                'order' => 1,
                'age_group' => 'kid',
                'content' => $badContent,
            ]);
            $this->postJson("/api/lessons/{$lesson->id}/complete", [])->assertStatus(422);
        }
    }
}
