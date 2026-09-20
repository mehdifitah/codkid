<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\User;
use Illuminate\Support\Facades\DB;

class TeacherController extends Controller
{
    /**
     * Ensure only teachers (or admins) can access
     */
    private function authorizeTeacher(Request $request)
    {
        if (!in_array($request->user()->role, ['teacher', 'admin'])) {
            abort(403, 'Unauthorized. Teachers only.');
        }
    }

    public function getStudents(Request $request)
    {
        $this->authorizeTeacher($request);

        // Fetch all students (since there is no strict classroom mapping in current DB)
        $students = User::where('role', 'student')
            ->select('id', 'name', 'email', 'age_group', 'created_at')
            ->get();

        foreach ($students as $student) {
            $progress = DB::table('progress')->where('user_id', $student->id)->first();
            $student->progress = $progress;
            
            $student->total_attempts = DB::table('challenge_attempts')->where('user_id', $student->id)->count();
            $student->successful_attempts = DB::table('challenge_attempts')->where('user_id', $student->id)->where('success', true)->count();
            $student->achievements_count = DB::table('user_achievements')->where('user_id', $student->id)->count();
            $student->projects_count = DB::table('projects')->where('user_id', $student->id)->count();
        }

        return response()->json($students);
    }

    public function getStudentDetails(Request $request, $id)
    {
        $this->authorizeTeacher($request);

        $student = User::where('role', 'student')->findOrFail($id);
        
        $progress = DB::table('progress')->where('user_id', $student->id)->first();
        
        // Get challenge attempts with challenge info
        $attempts = DB::table('challenge_attempts')
            ->join('challenges', 'challenge_attempts.challenge_id', '=', 'challenges.id')
            ->where('challenge_attempts.user_id', $student->id)
            ->select('challenge_attempts.*', 'challenges.title as challenge_title', 'challenges.difficulty')
            ->orderBy('challenge_attempts.created_at', 'desc')
            ->get();

        // Get achievements
        $achievements = DB::table('user_achievements')
            ->join('achievements', 'user_achievements.achievement_id', '=', 'achievements.id')
            ->where('user_achievements.user_id', $student->id)
            ->select('achievements.name', 'achievements.points', 'user_achievements.created_at')
            ->orderBy('user_achievements.created_at', 'desc')
            ->get();

        // Get projects
        $projects = DB::table('projects')
            ->where('user_id', $student->id)
            ->select('id', 'title', 'created_at')
            ->orderBy('created_at', 'desc')
            ->get();

        return response()->json([
            'student' => [
                'id' => $student->id,
                'name' => $student->name,
                'email' => $student->email,
                'age_group' => $student->age_group,
                'registered_at' => $student->created_at,
            ],
            'progress' => $progress,
            'attempts' => $attempts,
            'achievements' => $achievements,
            'projects' => $projects
        ]);
    }
}
