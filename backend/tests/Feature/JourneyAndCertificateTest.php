<?php

namespace Tests\Feature;

use Tests\TestCase;
use App\Models\User;
use App\Models\Level;
use App\Models\Lesson;
use App\Models\Certificate;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Laravel\Sanctum\Sanctum;

class JourneyAndCertificateTest extends TestCase
{
    use RefreshDatabase;

    protected function setUp(): void
    {
        parent::setUp();

        // Seed levels and lessons for both tracks
        $textLessonContent = json_encode([
            ['type' => 'text', 'title' => 'Intro', 'body' => 'Overview text for test']
        ]);

        for ($i = 1; $i <= 12; $i++) {
            $lvl = Level::create([
                'name' => "Kid Level {$i}",
                'description' => "Kid Level {$i} desc",
                'order' => $i,
                'age_group' => 'kid',
                'difficulty' => 'easy',
            ]);
            Lesson::create([
                'level_id' => $lvl->id,
                'title' => "Kid Lesson {$i}",
                'description' => "Desc",
                'order' => 1,
                'age_group' => 'kid',
                'content' => $textLessonContent,
            ]);
        }

        for ($i = 1; $i <= 16; $i++) {
            $lvl = Level::create([
                'name' => "Teen Level {$i}",
                'description' => "Teen Level {$i} desc",
                'order' => $i,
                'age_group' => 'teen',
                'difficulty' => 'medium',
            ]);
            Lesson::create([
                'level_id' => $lvl->id,
                'title' => "Teen Lesson {$i}",
                'description' => "Desc",
                'order' => 1,
                'age_group' => 'teen',
                'content' => $textLessonContent,
            ]);
        }
    }

    public function test_kid_and_teen_have_independent_learning_journeys(): void
    {
        $kid = User::create([
            'name' => 'Kid Charlie',
            'email' => 'charlie@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        $teen = User::create([
            'name' => 'Teen Taylor',
            'email' => 'taylor@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'teen',
        ]);

        Sanctum::actingAs($kid);
        $resKid = $this->getJson('/api/journey');
        $resKid->assertStatus(200);
        $resKid->assertJsonPath('progress.total_levels_count', 12);
        $resKid->assertJsonPath('student.age_group', 'kid');

        Sanctum::actingAs($teen);
        $resTeen = $this->getJson('/api/journey');
        $resTeen->assertStatus(200);
        $resTeen->assertJsonPath('progress.total_levels_count', 16);
        $resTeen->assertJsonPath('student.age_group', 'teen');
    }

    public function test_level_2_is_locked_until_level_1_completed(): void
    {
        $kid = User::create([
            'name' => 'Kid Locked',
            'email' => 'kidlocked@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        Sanctum::actingAs($kid);

        // Level 1 accessible
        $lvl1 = Level::where('age_group', 'kid')->where('order', 1)->first();
        $this->getJson("/api/levels/{$lvl1->id}")->assertStatus(200);

        // Level 2 locked
        $lvl2 = Level::where('age_group', 'kid')->where('order', 2)->first();
        $this->getJson("/api/levels/{$lvl2->id}")->assertStatus(403);

        // Complete level 1's lesson
        $les1 = Lesson::where('level_id', $lvl1->id)->first();
        $this->postJson("/api/lessons/{$les1->id}/complete")->assertStatus(200);

        // Level 2 now unlocked
        $this->getJson("/api/levels/{$lvl2->id}")->assertStatus(200);
    }

    public function test_incomplete_student_cannot_claim_certificate(): void
    {
        $kid = User::create([
            'name' => 'Kid Eager',
            'email' => 'kideager@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        Sanctum::actingAs($kid);
        $res = $this->postJson('/api/certificates/claim');
        $res->assertStatus(422);
    }

    public function test_completing_entire_path_issues_certificate_and_allows_pdf_download(): void
    {
        $kid = User::create([
            'name' => 'Kid Achiever',
            'email' => 'kidachiever@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        Sanctum::actingAs($kid);

        $kidLevels = Level::where('age_group', 'kid')->orderBy('order')->with('lessons')->get();
        foreach ($kidLevels as $l) {
            foreach ($l->lessons as $les) {
                $this->postJson("/api/lessons/{$les->id}/complete")->assertStatus(200);
            }
        }

        // Claim certificate
        $claimRes = $this->postJson('/api/certificates/claim');
        $claimRes->assertStatus(201);
        $claimRes->assertJsonPath('certificate.student_name', 'Kid Achiever');
        $claimRes->assertJsonPath('certificate.learning_path', 'kid');

        $certId = $claimRes->json('certificate.id');
        $certCode = $claimRes->json('certificate.certificate_id');

        // Download PDF
        $pdfRes = $this->get("/api/certificates/{$certId}/download");
        $pdfRes->assertStatus(200);
        $this->assertStringStartsWith('%PDF-', $pdfRes->getContent());

        // Unauthorized student cannot download other's certificate
        $otherStudent = User::create([
            'name' => 'Snooper Student',
            'email' => 'snooper@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);
        Sanctum::actingAs($otherStudent);
        $this->get("/api/certificates/{$certId}/download")->assertStatus(403);

        // Public verification works safely
        $verifyRes = $this->getJson("/api/certificates/verify/{$certCode}");
        $verifyRes->assertStatus(200);
        $verifyRes->assertJsonPath('valid', true);
        $verifyRes->assertJsonPath('track', 'Kid');
    }

    public function test_admin_can_view_journeys_certificates_and_revoke(): void
    {
        $admin = User::create([
            'name' => 'Admin User',
            'email' => 'admin@test.com',
            'password' => bcrypt('password123'),
            'role' => 'admin',
            'age_group' => 'teen',
        ]);

        $student = User::create([
            'name' => 'Student Alex',
            'email' => 'alex@test.com',
            'password' => bcrypt('password123'),
            'role' => 'student',
            'age_group' => 'kid',
        ]);

        $cert = Certificate::create([
            'certificate_id' => 'CK-KID-2026-TEST01',
            'verification_token' => 'test-uuid-token',
            'user_id' => $student->id,
            'student_name' => 'Student Alex',
            'learning_path' => 'kid',
            'path_title' => 'Kid Track: 12 Levels',
            'issued_at' => now(),
            'status' => 'active',
        ]);

        Sanctum::actingAs($admin);

        // Admin journeys endpoint
        $journeysRes = $this->getJson('/api/admin/journeys');
        $journeysRes->assertStatus(200);
        $this->assertNotEmpty($journeysRes->json());

        // Admin certificates endpoint
        $certsRes = $this->getJson('/api/admin/certificates');
        $certsRes->assertStatus(200);
        $this->assertCount(1, $certsRes->json());

        // Admin can download certificate PDF
        $pdfRes = $this->get("/api/certificates/{$cert->id}/download");
        $pdfRes->assertStatus(200);

        // Admin can revoke certificate
        $revokeRes = $this->postJson("/api/admin/certificates/{$cert->id}/revoke", [
            'reason' => 'Audit test revocation reason',
        ]);
        $revokeRes->assertStatus(200);
        $this->assertEquals('revoked', $cert->fresh()->status);

        // Verification endpoint now reflects revocation
        $verifyRes = $this->getJson('/api/certificates/verify/CK-KID-2026-TEST01');
        $verifyRes->assertStatus(200);
        $verifyRes->assertJsonPath('valid', false);
        $verifyRes->assertJsonPath('status', 'revoked');
    }
}
