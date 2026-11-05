<?php

namespace App\Services;

use App\Models\User;
use App\Models\Certificate;
use Illuminate\Support\Str;
use Dompdf\Dompdf;
use Dompdf\Options;
use Illuminate\Validation\ValidationException;

class CertificateService
{
    protected JourneyService $journeyService;

    public function __construct(JourneyService $journeyService)
    {
        $this->journeyService = $journeyService;
    }

    public function issueCertificate(User $user): Certificate
    {
        $journey = $this->journeyService->getStudentJourney($user);
        $ageGroup = $user->age_group;

        if (!$journey['progress']['is_completed'] && !$user->isDemo()) {
            throw ValidationException::withMessages([
                'journey' => [
                    "You have completed {$journey['progress']['completed_levels_count']} of {$journey['progress']['total_levels_count']} levels. Complete all levels and the final activity to claim your certificate."
                ]
            ]);
        }

        // Idempotency: If already issued, return existing certificate
        $existing = Certificate::where('user_id', $user->id)
            ->where('learning_path', $ageGroup)
            ->first();

        if ($existing) {
            return $existing;
        }

        $isDemo = $user->isDemo();
        $basePrefix = strtoupper($ageGroup === 'teen' ? 'CK-TEEN' : 'CK-KID');
        $prefix = $isDemo ? "DEMO-{$basePrefix}" : $basePrefix;
        $year = date('Y');
        $randomCode = strtoupper(Str::random(6));
        $certId = "{$prefix}-{$year}-{$randomCode}";

        $pathTitle = $journey['path_info']['title'];
        if ($isDemo) {
            $pathTitle .= ' [DEMO PRESENTATION]';
        }

        $metadata = [
            'xp' => $journey['progress']['xp'],
            'completed_levels' => $journey['progress']['completed_levels_count'],
            'total_levels' => $journey['progress']['total_levels_count'],
            'achievements_count' => count($journey['achievements']),
            'is_demo' => $isDemo,
        ];

        if ($isDemo) {
            $metadata['demo_notice'] = 'GRADUATION PRESENTATION DEMO — Official Academic Demonstration Only';
        }

        return Certificate::create([
            'certificate_id' => $certId,
            'verification_token' => (string) Str::uuid(),
            'user_id' => $user->id,
            'student_name' => $user->name,
            'learning_path' => $ageGroup,
            'path_title' => $pathTitle,
            'issued_at' => now(),
            'status' => 'active',
            'metadata' => $metadata,
        ]);
    }

    public function generatePdf(Certificate $certificate): string
    {
        $options = new Options();
        $options->set('isHtml5ParserEnabled', true);
        $options->set('isRemoteEnabled', false);
        $options->set('defaultFont', 'Helvetica');

        $dompdf = new Dompdf($options);
        $dompdf->setPaper('letter', 'landscape');

        $html = $this->renderCertificateHtml($certificate);
        $dompdf->loadHtml($html);
        $dompdf->render();

        return $dompdf->output();
    }

    private function renderCertificateHtml(Certificate $certificate): string
    {
        $studentName = htmlspecialchars($certificate->student_name, ENT_QUOTES, 'UTF-8');
        $trackTitle = htmlspecialchars($certificate->path_title, ENT_QUOTES, 'UTF-8');
        $certId = htmlspecialchars($certificate->certificate_id, ENT_QUOTES, 'UTF-8');
        $issueDate = $certificate->issued_at ? $certificate->issued_at->format('F j, Y') : date('F j, Y');
        $isTeen = $certificate->learning_path === 'teen';
        
        $primaryColor = $isTeen ? '#4f46e5' : '#0284c7';
        $accentColor = $isTeen ? '#06b6d4' : '#f59e0b';
        $bgGradient = $isTeen ? '#0f172a' : '#f8fafc';
        $textColor = $isTeen ? '#f8fafc' : '#0f172a';
        $subtitleColor = $isTeen ? '#94a3b8' : '#475569';
        $cardBg = $isTeen ? '#1e293b' : '#ffffff';

        $isDemo = str_starts_with($certificate->certificate_id, 'DEMO-') || (!empty($certificate->metadata['is_demo']));
        $demoBannerHtml = $isDemo ? '<div style="background-color: #f59e0b; color: #0f172a; font-weight: 900; font-size: 11px; letter-spacing: 2px; padding: 6px 12px; border-radius: 6px; margin-bottom: 12px; text-transform: uppercase;">🎓 DEMONSTRATION CERTIFICATE — FOR ACADEMIC EVALUATION ONLY</div>' : '';
        $sealText = $isDemo ? 'Academic Demo' : 'Verified Credential';

        return <<<HTML
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
    @page {
        size: letter landscape;
        margin: 0;
    }
    body {
        margin: 0;
        padding: 0;
        font-family: 'Helvetica', 'Arial', sans-serif;
        background-color: {$bgGradient};
        color: {$textColor};
    }
    .cert-wrapper {
        box-sizing: border-box;
        width: 100%;
        height: 100%;
        padding: 24px;
    }
    .cert-border {
        box-sizing: border-box;
        width: 100%;
        height: 100%;
        border: 4px solid {$primaryColor};
        padding: 8px;
        background-color: {$cardBg};
    }
    .cert-inner {
        box-sizing: border-box;
        width: 100%;
        height: 100%;
        border: 2px dashed {$accentColor};
        padding: 28px 40px;
        text-align: center;
        position: relative;
    }
    .brand-title {
        font-size: 26px;
        font-weight: 900;
        letter-spacing: 2px;
        color: {$primaryColor};
        margin: 0;
        text-transform: uppercase;
    }
    .cert-heading {
        font-size: 32px;
        font-weight: 900;
        letter-spacing: 4px;
        color: {$textColor};
        margin: 10px 0 6px 0;
        text-transform: uppercase;
    }
    .cert-subheading {
        font-size: 13px;
        font-weight: 600;
        letter-spacing: 2px;
        color: {$subtitleColor};
        text-transform: uppercase;
        margin-bottom: 20px;
    }
    .presented-to {
        font-size: 14px;
        font-style: italic;
        color: {$subtitleColor};
        margin-bottom: 12px;
    }
    .student-name {
        font-size: 40px;
        font-weight: 900;
        color: {$primaryColor};
        border-bottom: 2px solid {$accentColor};
        display: inline-block;
        padding: 0 30px 8px 30px;
        margin-bottom: 18px;
        letter-spacing: 1px;
    }
    .cert-body {
        font-size: 14px;
        line-height: 1.6;
        color: {$subtitleColor};
        max-width: 650px;
        margin: 0 auto 24px auto;
    }
    .track-badge {
        display: inline-block;
        background-color: {$primaryColor};
        color: #ffffff;
        font-size: 14px;
        font-weight: 800;
        padding: 6px 20px;
        border-radius: 20px;
        margin: 6px 0 16px 0;
    }
    .footer-table {
        width: 100%;
        margin-top: 15px;
    }
    .footer-col {
        width: 33.33%;
        vertical-align: bottom;
    }
    .meta-label {
        font-size: 10px;
        font-weight: 800;
        color: {$subtitleColor};
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .meta-val {
        font-size: 13px;
        font-weight: 700;
        color: {$textColor};
        margin-top: 4px;
    }
    .seal {
        width: 80px;
        height: 80px;
        border: 3px solid {$accentColor};
        border-radius: 50%;
        margin: 0 auto;
        display: inline-block;
        text-align: center;
        line-height: 74px;
        font-size: 28px;
    }
</style>
</head>
<body>
<div class="cert-wrapper">
    <div class="cert-border">
        <div class="cert-inner">
            {$demoBannerHtml}
            <h3 class="brand-title">CodeKid Academy</h3>
            <h1 class="cert-heading">Certificate of Completion</h1>
            <p class="cert-subheading">Official Computer Science Learning Credential</p>

            <p class="presented-to">This is proudly awarded to</p>
            <div class="student-name">{$studentName}</div>

            <div>
                <span class="track-badge">{$trackTitle}</span>
            </div>

            <p class="cert-body">
                For outstanding dedication in completing the full curriculum, mastering algorithmic thinking, 
                computational logic, problem-solving, and successfully passing the capstone programming activity.
            </p>

            <table class="footer-table">
                <tr>
                    <td class="footer-col" style="text-align: left;">
                        <div class="meta-label">Date of Issue</div>
                        <div class="meta-val">{$issueDate}</div>
                        <div class="meta-label" style="margin-top: 8px;">Certificate ID</div>
                        <div class="meta-val" style="font-family: monospace;">{$certId}</div>
                    </td>
                    <td class="footer-col" style="text-align: center;">
                        <div class="seal">★</div>
                        <div class="meta-label" style="margin-top: 4px;">{$sealText}</div>
                    </td>
                    <td class="footer-col" style="text-align: right;">
                        <div style="font-size: 18px; font-weight: 900; font-style: italic; color: {$primaryColor};">CodeKid Team</div>
                        <div style="border-top: 1px solid {$subtitleColor}; margin-top: 4px; padding-top: 4px;">
                            <span class="meta-label">Official Academic Validator</span>
                        </div>
                    </td>
                </tr>
            </table>
        </div>
    </div>
</div>
</body>
</html>
HTML;
    }
}
