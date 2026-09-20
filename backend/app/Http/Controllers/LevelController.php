<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\Level;

class LevelController extends Controller
{
    public function index(Request $request)
    {
        $ageGroup = $request->user()->age_group ?? 'kids';
        $levels = Level::with(['lessons' => function($q) use ($ageGroup) {
            $q->where('age_group', $ageGroup)->orderBy('order');
        }])->orderBy('order')->get();
        return response()->json($levels);
    }

    public function show(Request $request, $id)
    {
        $ageGroup = $request->user()->age_group ?? 'kids';
        return response()->json(Level::with(['lessons' => function($query) use ($ageGroup) {
            $query->where('age_group', $ageGroup)->orderBy('order');
        }, 'challenges'])->findOrFail($id));
    }
}
