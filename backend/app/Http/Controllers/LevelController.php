<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\Level;
use App\Models\User;
use App\Services\JourneyService;

class LevelController extends Controller
{
    protected JourneyService $journeyService;

    public function __construct(JourneyService $journeyService)
    {
        $this->journeyService = $journeyService;
    }

    public function index(Request $request)
    {
        $user = $request->user();
        $ageGroup = User::normalizeAgeGroup($user->age_group);
        $query = Level::query();
        if ($ageGroup) {
            $query->whereIn('age_group', [$ageGroup, $ageGroup . 's']);
        }
        $levels = $query->with(['lessons' => function($q) use ($ageGroup) {
            if ($ageGroup) {
                $q->whereIn('age_group', [$ageGroup, $ageGroup . 's'])->orderBy('order');
            } else {
                $q->orderBy('order');
            }
        }])->orderBy('order')->get();

        if ($user && $user->role === 'student') {
            $journey = $this->journeyService->getStudentJourney($user);
            $journeyLevelsMap = collect($journey['levels'])->keyBy('id');

            $levels->transform(function($lvl) use ($journeyLevelsMap) {
                $jLvl = $journeyLevelsMap->get($lvl->id);
                $lvl->is_unlocked = $jLvl ? $jLvl['is_unlocked'] : ($lvl->order == 1);
                $lvl->is_completed = $jLvl ? $jLvl['is_completed'] : false;
                $lvl->is_current = $jLvl ? $jLvl['is_current'] : false;
                return $lvl;
            });
        }

        return response()->json($levels);
    }

    public function show(Request $request, $id)
    {
        $user = $request->user();
        $ageGroup = User::normalizeAgeGroup($user->age_group);
        $level = Level::with(['lessons' => function($query) use ($ageGroup) {
            if ($ageGroup) {
                $query->whereIn('age_group', [$ageGroup, $ageGroup . 's'])->orderBy('order');
            } else {
                $query->orderBy('order');
            }
        }, 'challenges'])->findOrFail($id);

        if ($user && $user->role === 'student') {
            if ($ageGroup && $level->age_group && $level->age_group !== $ageGroup) {
                abort(403, 'Unauthorized. This level is not available for your age group.');
            }

            if (!$this->journeyService->isLevelUnlocked($user, $level)) {
                abort(403, 'Unauthorized. This level is locked. Complete previous levels to unlock.');
            }
        }

        return response()->json($level);
    }
}
