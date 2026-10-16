<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\Certificate;
use App\Services\CertificateService;
use App\Services\JourneyService;

class CertificateController extends Controller
{
    protected CertificateService $certificateService;
    protected JourneyService $journeyService;

    public function __construct(CertificateService $certificateService, JourneyService $journeyService)
    {
        $this->certificateService = $certificateService;
        $this->journeyService = $journeyService;
    }

    public function claim(Request $request)
    {
        $user = $request->user();
        if ($user->role !== 'student') {
            return response()->json(['message' => 'Only student accounts are eligible for completion certificates.'], 403);
        }

        $certificate = $this->certificateService->issueCertificate($user);
        return response()->json([
            'message' => 'Congratulations! Your certificate of completion has been officially issued.',
            'certificate' => $certificate,
        ], 201);
    }

    public function myCertificate(Request $request)
    {
        $user = $request->user();
        $certificate = Certificate::where('user_id', $user->id)
            ->where('learning_path', $user->age_group)
            ->first();

        if (!$certificate) {
            return response()->json(['message' => 'No certificate found.'], 404);
        }

        return response()->json($certificate);
    }

    public function downloadPdf(Request $request, $id)
    {
        $user = $request->user();
        $certificate = Certificate::findOrFail($id);

        // Authorization check: Only the student owner or an admin may download
        if ($certificate->user_id !== $user->id && $user->role !== 'admin') {
            abort(403, 'Unauthorized access to certificate document.');
        }

        if ($certificate->isRevoked()) {
            return response()->json([
                'message' => 'This certificate has been revoked.',
                'reason' => $certificate->revoked_reason,
            ], 410);
        }

        $pdfContent = $this->certificateService->generatePdf($certificate);
        $fileName = "CodeKid-Certificate-{$certificate->certificate_id}.pdf";

        return response($pdfContent, 200, [
            'Content-Type' => 'application/pdf',
            'Content-Disposition' => "attachment; filename=\"{$fileName}\"",
            'Cache-Control' => 'no-cache, no-store, must-revalidate',
        ]);
    }

    public function verify(Request $request, $identifier)
    {
        $certificate = Certificate::where('verification_token', $identifier)
            ->orWhere('certificate_id', $identifier)
            ->first();

        if (!$certificate) {
            return response()->json([
                'valid' => false,
                'message' => 'Certificate not found or invalid identifier.'
            ], 404);
        }

        // Minimal safe public payload protecting child privacy
        $nameParts = explode(' ', trim($certificate->student_name));
        $first = $nameParts[0] ?? 'Student';
        $lastInitial = count($nameParts) > 1 ? strtoupper(substr(end($nameParts), 0, 1)) . '.' : '';
        $displayName = trim("{$first} {$lastInitial}");

        return response()->json([
            'valid' => !$certificate->isRevoked(),
            'status' => $certificate->status,
            'certificate_id' => $certificate->certificate_id,
            'student' => $displayName,
            'learning_path' => $certificate->path_title,
            'track' => ucfirst($certificate->learning_path),
            'issued_at' => $certificate->issued_at ? $certificate->issued_at->format('Y-m-d') : null,
            'issuer' => 'CodeKid Learning Platform',
            'revoked_reason' => $certificate->isRevoked() ? $certificate->revoked_reason : null,
        ]);
    }
}
