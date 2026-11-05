<?php

namespace Tests\Feature;

use Tests\TestCase;
use App\Models\User;
use App\Models\Level;
use App\Models\Lesson;
use App\Models\Certificate;
use App\Services\DemoAccountService;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Support\Facades\Artisan;
use Illuminate\Support\Facades\DB;
use Laravel\Sanctum\Sanctum;

class DemoAccountTest extends TestCase
{
    use RefreshDatabase;

    protected function setUp(): void
    {
        parent::setUp();

        // Seed 12 Kid levels and lessons
        for ($i = 1; $i <= 12; $i++) {
            $lvl = Level::create([
                'name' => "Kid Level {$i}",
                'description' => "Kid Level {$i} desc",
                'order' => $i,
                'age_group' => 'kid',
                'difficulty' => 'easy',
            ]);

            $content = [
                [
                    'type' => 'text',
                    'badge' => 'LEARN',
                    'title' => "Learn Level {$i}",
                    'body' => 'Instructional text',
                ],
                [
                    'type' => 'interactive',
                    'interactiveType' => 'think',
                    'badge' => 'THINK',
                    'question' => 'Does a program need instructions?',
                    'options' => ['No', 'Yes, it needs instructions'],
                    'correct' => 1,
                ],
                [
                    'type' => 'interactive',
                    'interactiveType' => 'try',
                    'badge' => 'TRY',
                    'title' => 'Complete the step',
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

            Lesson::create([
                'id' => $i,
                'level_id' => $lvl->id,
                'title' => "Kid Lesson {$i}",
                'description' => "Desc",
                'order' => 1,
                'age_group' => 'kid',
                'content' => json_encode($content),
            ]);
        }
    }

    public function test_artisan_setup_demo_command_creates_demo_student(): void
    {
        Artisan::call('codekid:setup-demo', [
            '--email' => 'demo.kid@codekid.test',
            '--password' => 'DemoGraduation2026!'
        ]);

        $user = User::where('email', 'demo.kid@codekid.test')->first();
        $this->assertNotNull($user);
        $this->assertEquals('student', $user->role);
        $this->assertEquals('kid', $user->age_group);
        $this->assertTrue($user->isDemo());

        // Check progress pre-graduation state: 11 levels and 11 lessons completed
        $progress = DB::table('progress')->where('user_id', $user->id)->first();
        $this->assertNotNull($progress);
        $this->assertEquals(11, $progress->completed_lessons);
        $this->assertEquals(110, $progress->xp);
        $this->assertEquals(0, $progress->journey_completed);
        $this->assertEquals(12, $progress->current_level_id);

        $completedLessonIds = json_decode($progress->completed_lesson_ids, true);
        $this->assertCount(11, $completedLessonIds);
        $this->assertNotContains(12, $completedLessonIds);

        // Certificate is pre-issued for one-click graduation presentation demo
        $cert = Certificate::where('user_id', $user->id)->first();
        $this->assertNotNull($cert);
        $this->assertStringStartsWith('DEMO-CK-KID-', $cert->certificate_id);
    }

    public function test_demo_journey_status_shows_level_12_unlocked_and_incomplete(): void
    {
        $user = app(DemoAccountService::class)->setupDemoUser();
        Sanctum::actingAs($user);

        $response = $this->getJson('/api/journey');
        $response->assertStatus(200);

        $data = $response->json();
        $this->assertEquals(11, $data['progress']['completed_levels_count']);
        $this->assertEquals(12, $data['progress']['total_levels_count']);
        $this->assertEquals(92, $data['progress']['percentage']);
        $this->assertFalse($data['progress']['is_completed']);
        $this->assertEquals('/learn/12/lesson/12', $data['resume_target']['url']);

        // Final level 12 is unlocked but not completed
        $level12 = collect($data['levels'])->firstWhere('order', 12);
        $this->assertNotNull($level12);
        $this->assertTrue($level12['is_unlocked']);
        $this->assertFalse($level12['is_completed']);
        $this->assertTrue($level12['is_current']);
    }

    public function test_demo_student_has_one_click_certificate_access_without_completing_final_activity(): void
    {
        $user = app(DemoAccountService::class)->setupDemoUser();
        Sanctum::actingAs($user);

        // Demo student can claim or fetch certificate immediately
        $response = $this->postJson('/api/certificates/claim');
        $this->assertContains($response->status(), [200, 201]);
        $data = $response->json('certificate');
        $this->assertNotNull($data);
        $this->assertStringStartsWith('DEMO-CK-KID-', $data['certificate_id']);
        $this->assertTrue((bool) ($data['metadata']['is_demo'] ?? false));

        // And can download the PDF
        $pdfRes = $this->get('/api/certificates/' . $data['id'] . '/download');
        $pdfRes->assertStatus(200);
        $this->assertEquals('application/pdf', $pdfRes->headers->get('Content-Type'));
    }

    public function test_non_demo_student_with_incomplete_journey_is_strictly_rejected_from_claiming(): void
    {
        $regularStudent = User::create([
            'name' => 'Regular Incomplete Student',
            'email' => 'regular_incomplete@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
            'is_demo' => false,
        ]);
        Sanctum::actingAs($regularStudent);

        $response = $this->postJson('/api/certificates/claim');
        $response->assertStatus(422);
        $response->assertJsonValidationErrors(['journey']);
    }

    public function test_completing_final_activity_completes_journey_and_issues_demo_certificate(): void
    {
        $user = app(DemoAccountService::class)->setupDemoUser();
        Sanctum::actingAs($user);

        // Solve Lesson 12: Quiz answer 1, and 2 moves to target (2,0)
        $validPayload = [
            'think_answer' => 1,
            'try_commands' => [
                ['type' => 'MOVE'],
                ['type' => 'MOVE'],
            ],
        ];

        $completeRes = $this->postJson('/api/lessons/12/complete', $validPayload);
        $completeRes->assertStatus(200);
        $this->assertTrue($completeRes->json('journey.is_completed'));
        $this->assertEquals(12, $completeRes->json('journey.completed_levels_count'));

        // Claim Certificate
        $claimRes = $this->postJson('/api/certificates/claim');
        $claimRes->assertStatus(201);

        $cert = $claimRes->json('certificate');
        $this->assertNotNull($cert);
        $this->assertStringStartsWith('DEMO-CK-KID-', $cert['certificate_id']);
        $this->assertStringContainsString('[DEMO PRESENTATION]', $cert['path_title']);
        $this->assertTrue($cert['metadata']['is_demo']);

        // Download PDF test
        $downloadRes = $this->get('/api/certificates/' . $cert['id'] . '/download');
        $downloadRes->assertStatus(200);
        $this->assertEquals('application/pdf', $downloadRes->headers->get('Content-Type'));
    }

    public function test_normal_page_refreshes_do_not_reset_earned_demo_certificate(): void
    {
        $user = app(DemoAccountService::class)->setupDemoUser();
        Sanctum::actingAs($user);

        // Complete lesson 12 & claim cert
        $validPayload = [
            'think_answer' => 1,
            'try_commands' => [
                ['type' => 'MOVE'],
                ['type' => 'MOVE'],
            ],
        ];
        $this->postJson('/api/lessons/12/complete', $validPayload);
        $this->postJson('/api/certificates/claim');

        // Repeated simulated page refreshes (/api/me, /api/journey, /api/certificates/my-certificate)
        for ($i = 0; $i < 3; $i++) {
            $meRes = $this->getJson('/api/me');
            $meRes->assertStatus(200);

            $certRes = $this->getJson('/api/certificates/my-certificate');
            $certRes->assertStatus(200);
            $this->assertNotNull($certRes->json('certificate_id'));
            $this->assertStringStartsWith('DEMO-CK-KID-', $certRes->json('certificate_id'));
        }
    }

    public function test_logging_in_again_resets_demo_student_state_automatically(): void
    {
        $user = app(DemoAccountService::class)->setupDemoUser();
        Sanctum::actingAs($user);

        // Complete and earn cert
        $validPayload = [
            'think_answer' => 1,
            'try_commands' => [
                ['type' => 'MOVE'],
                ['type' => 'MOVE'],
            ],
        ];
        $this->postJson('/api/lessons/12/complete', $validPayload);
        $this->postJson('/api/certificates/claim');

        $this->assertDatabaseHas('certificates', ['user_id' => $user->id]);

        // Presenter logs back in
        $loginRes = $this->postJson('/api/login', [
            'email' => 'demo.kid@codekid.test',
            'password' => 'DemoGraduation2026!'
        ]);
        $loginRes->assertStatus(200);

        // Assert progress is reset to 11/12 and demo certificate is freshly ready
        $this->assertDatabaseHas('certificates', ['user_id' => $user->id]);
        $cert = Certificate::where('user_id', $user->id)->first();
        $this->assertNotNull($cert);
        $this->assertStringStartsWith('DEMO-CK-KID-', $cert->certificate_id);

        $progress = DB::table('progress')->where('user_id', $user->id)->first();
        $this->assertEquals(11, $progress->completed_lessons);
        $this->assertEquals(110, $progress->xp);
        $this->assertEquals(0, $progress->journey_completed);
    }

    public function test_other_student_cannot_download_demo_student_certificate(): void
    {
        $demoUser = app(DemoAccountService::class)->setupDemoUser();
        $demoCert = Certificate::where('user_id', $demoUser->id)->first();
        $this->assertNotNull($demoCert);

        $otherStudent = User::create([
            'name' => 'Other Random Student',
            'email' => 'other_student@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
            'is_demo' => false,
        ]);
        Sanctum::actingAs($otherStudent);

        $response = $this->get('/api/certificates/' . $demoCert->id . '/download');
        $response->assertStatus(403);
    }

    public function test_manual_demo_reset_endpoint_works_for_demo_user(): void
    {
        $user = app(DemoAccountService::class)->setupDemoUser();
        Sanctum::actingAs($user);

        $response = $this->postJson('/api/demo/reset');
        $response->assertStatus(200);
        $response->assertJsonFragment(['message' => 'Presentation demo account successfully reset to Level 12 Capstone state (11/12 levels completed).']);
    }

    public function test_non_demo_students_and_admins_cannot_use_demo_reset(): void
    {
        // Normal student
        $regularStudent = User::factory()->create([
            'role' => 'student',
            'age_group' => 'kid',
            'is_demo' => false,
        ]);
        Sanctum::actingAs($regularStudent);

        $resStudent = $this->postJson('/api/demo/reset');
        $resStudent->assertStatus(403);

        // Admin
        $admin = User::factory()->create([
            'role' => 'admin',
            'is_demo' => false,
        ]);
        Sanctum::actingAs($admin);

        $resAdmin = $this->postJson('/api/demo/reset');
        $resAdmin->assertStatus(403);
    }
}
