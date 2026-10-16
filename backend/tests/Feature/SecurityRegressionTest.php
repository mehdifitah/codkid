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
            'password' => 'secret123',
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
}
