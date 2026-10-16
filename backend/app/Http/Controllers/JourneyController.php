<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Services\JourneyService;

class JourneyController extends Controller
{
    protected JourneyService $journeyService;

    public function __construct(JourneyService $journeyService)
    {
        $this->journeyService = $journeyService;
    }

    public function show(Request $request)
    {
        $user = $request->user();
        if ($user->role !== 'student') {
            return response()->json([
                'message' => 'Journey is designed for student accounts.',
                'role' => $user->role
            ], 200);
        }

        $journey = $this->journeyService->getStudentJourney($user);
        return response()->json($journey);
    }
}
