<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\User;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Hash;
use Illuminate\Validation\Rule;
use Illuminate\Validation\Rules\Password;

class AdminController extends Controller
{
    private function authorizeAdmin(Request $request)
    {
        if ($request->user()->role !== 'admin') {
            abort(403, 'Unauthorized. Administrators only.');
        }
    }

    public function getStats(Request $request)
    {
        $this->authorizeAdmin($request);

        return response()->json([
            'users_count' => User::count(),
            'students_count' => User::where('role', 'student')->count(),
            'teachers_count' => User::where('role', 'teacher')->count(),
            'kids_count' => User::where('role', 'student')->where('age_group', 'kid')->count(),
            'teens_count' => User::where('role', 'student')->where('age_group', 'teen')->count(),
            'levels_count' => DB::table('levels')->count(),
            'lessons_count' => DB::table('lessons')->count(),
            'challenges_count' => DB::table('challenges')->count(),
            'projects_count' => DB::table('projects')->count(),
            'achievements_count' => DB::table('achievements')->count(),
        ]);
    }

    public function getUsers(Request $request)
    {
        $this->authorizeAdmin($request);
        return response()->json(User::orderBy('created_at', 'desc')->get());
    }

    public function storeUser(Request $request)
    {
        $this->authorizeAdmin($request);

        if (is_string($request->email)) {
            $request->merge(['email' => strtolower(trim($request->email))]);
        }

        $request->validate([
            'name' => 'required|string|max:255',
            'email' => 'required|string|email|max:255|unique:users',
            'password' => ['required', 'string', Password::min(12)->max(128)],
            'role' => ['required', Rule::in(['student', 'admin'])],
            'age_group' => ['required', Rule::in(['kid', 'kids', 'teen', 'teens'])],
        ]);

        $user = User::create([
            'name' => $request->name,
            'email' => $request->email,
            'password' => Hash::make($request->password),
            'role' => $request->role,
            'age_group' => User::normalizeAgeGroup($request->age_group),
        ]);

        return response()->json($user, 201);
    }

    public function updateUser(Request $request, $id)
    {
        $this->authorizeAdmin($request);

        $user = User::findOrFail($id);

        if (is_string($request->email)) {
            $request->merge(['email' => strtolower(trim($request->email))]);
        }

        $request->validate([
            'name' => 'required|string|max:255',
            'email' => ['required', 'string', 'email', 'max:255', Rule::unique('users')->ignore($user->id)],
            'role' => ['required', Rule::in(['student', 'admin'])],
            'age_group' => ['required', Rule::in(['kid', 'kids', 'teen', 'teens'])],
        ]);

        $user->update([
            'name' => $request->name,
            'email' => $request->email,
            'role' => $request->role,
            'age_group' => User::normalizeAgeGroup($request->age_group),
        ]);

        if ($request->filled('password')) {
            $request->validate(['password' => ['string', Password::min(12)->max(128)]]);
            $user->update(['password' => Hash::make($request->password)]);
        }

        return response()->json($user);
    }

    public function destroyUser(Request $request, $id)
    {
        $this->authorizeAdmin($request);
        
        if ($request->user()->id == $id) {
            abort(400, 'Cannot delete yourself.');
        }

        $user = User::findOrFail($id);
        $user->delete();

        return response()->json(['message' => 'User deleted successfully.']);
    }

    public function getJourneys(Request $request)
    {
        $this->authorizeAdmin($request);

        $journeyService = app(\App\Services\JourneyService::class);
        $students = User::where('role', 'student')->orderBy('name')->get();

        $journeys = $students->map(function($student) use ($journeyService) {
            $j = $journeyService->getStudentJourney($student);
            return [
                'user_id' => $student->id,
                'name' => $student->name,
                'email' => $student->email,
                'age_group' => $student->age_group,
                'completed_levels_count' => $j['progress']['completed_levels_count'],
                'total_levels_count' => $j['progress']['total_levels_count'],
                'percentage' => $j['progress']['percentage'],
                'is_completed' => $j['progress']['is_completed'],
                'completed_at' => $j['progress']['completed_at'],
                'xp' => $j['progress']['xp'],
                'certificate' => $j['certificate'],
            ];
        });

        return response()->json($journeys);
    }

    public function getCertificates(Request $request)
    {
        $this->authorizeAdmin($request);

        $certificates = \App\Models\Certificate::with('user')
            ->orderBy('issued_at', 'desc')
            ->get();

        return response()->json($certificates);
    }

    public function revokeCertificate(Request $request, $id)
    {
        $this->authorizeAdmin($request);

        $request->validate([
            'reason' => 'required|string|min:5|max:500',
        ]);

        $certificate = \App\Models\Certificate::findOrFail($id);
        $certificate->update([
            'status' => 'revoked',
            'revoked_reason' => $request->reason,
            'revoked_at' => now(),
        ]);

        return response()->json([
            'message' => 'Certificate has been revoked with auditable reason recorded.',
            'certificate' => $certificate,
        ]);
    }
}
