<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Services\DemoAccountService;

class DemoController extends Controller
{
    protected DemoAccountService $demoService;

    public function __construct(DemoAccountService $demoService)
    {
        $this->demoService = $demoService;
    }

    /**
     * Reset the demo student account back to its pre-graduation capstone state (11/12 levels completed).
     * Strictly restricted to the verified demo student account.
     */
    public function reset(Request $request)
    {
        $user = $request->user();

        if (!$user || !$user->isDemo()) {
            return response()->json([
                'message' => 'Forbidden. This action is strictly restricted to the presentation demo student account.'
            ], 403);
        }

        $this->demoService->resetDemoState($user);

        return response()->json([
            'message' => 'Presentation demo account successfully reset to 100% completed state (all levels, lessons, challenges, games, and projects completed).',
            'user' => $user->fresh(),
        ]);
    }
}
