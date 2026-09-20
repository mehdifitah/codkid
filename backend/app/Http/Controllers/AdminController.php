<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\User;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Hash;
use Illuminate\Validation\Rule;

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

        $request->validate([
            'name' => 'required|string|max:255',
            'email' => 'required|string|email|max:255|unique:users',
            'password' => 'required|string|min:8',
            'role' => ['required', Rule::in(['student', 'teacher', 'admin'])],
            'age_group' => ['required', Rule::in(['kids', 'teen'])],
        ]);

        $user = User::create([
            'name' => $request->name,
            'email' => $request->email,
            'password' => Hash::make($request->password),
            'role' => $request->role,
            'age_group' => $request->age_group,
        ]);

        return response()->json($user, 201);
    }

    public function updateUser(Request $request, $id)
    {
        $this->authorizeAdmin($request);

        $user = User::findOrFail($id);

        $request->validate([
            'name' => 'required|string|max:255',
            'email' => ['required', 'string', 'email', 'max:255', Rule::unique('users')->ignore($user->id)],
            'role' => ['required', Rule::in(['student', 'teacher', 'admin'])],
            'age_group' => ['required', Rule::in(['kids', 'teen'])],
        ]);

        $user->update([
            'name' => $request->name,
            'email' => $request->email,
            'role' => $request->role,
            'age_group' => $request->age_group,
        ]);

        if ($request->filled('password')) {
            $request->validate(['password' => 'string|min:8']);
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
}
