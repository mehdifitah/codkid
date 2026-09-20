<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\User;
use Illuminate\Support\Facades\Hash;
use Illuminate\Validation\ValidationException;
use Illuminate\Support\Facades\DB;

class AuthController extends Controller
{
    public function register(Request $request)
    {
        $request->validate([
            'name' => 'required|string|max:255',
            'email' => 'required|string|email|max:255|unique:users',
            'password' => 'required|string|min:6',
            'role' => 'required|in:student,teacher,admin',
            'age_group' => 'required|in:kids,teen',
        ]);

        $role = $request->role ?? 'student';

        DB::beginTransaction();
        try {
            $user = User::create([
                'name' => $request->name,
                'email' => $request->email,
                'password' => Hash::make($request->password),
                'role' => $request->role,
                'age_group' => $request->age_group,
            ]);

            if ($role === 'student') {
                DB::table('child_profiles')->insert([
                    'user_id' => $user->id,
                    'avatar' => 'default.png',
                    'created_at' => now(),
                    'updated_at' => now(),
                ]);
                
                DB::table('progress')->insert([
                    'user_id' => $user->id,
                    'xp' => 0,
                    'completed_lessons' => 0,
                    'completed_challenges' => 0,
                    'created_at' => now(),
                    'updated_at' => now(),
                ]);
            }
            DB::commit();

            return response()->json([
                'message' => 'User successfully registered',
                'user' => $user,
                'token' => $user->createToken('auth_token')->plainTextToken
            ], 201);
        } catch (\Exception $e) {
            DB::rollBack();
            return response()->json(['message' => 'Registration failed', 'error' => $e->getMessage()], 500);
        }
    }

    public function login(Request $request)
    {
        $request->validate([
            'email' => 'required|email',
            'password' => 'required',
        ]);

        $user = User::where('email', $request->email)->first();

        if (!$user || !Hash::check($request->password, $user->password)) {
            throw ValidationException::withMessages([
                'email' => ['The provided credentials are incorrect.'],
            ]);
        }

        return response()->json([
            'message' => 'Login successful',
            'user' => $user,
            'token' => $user->createToken('auth_token')->plainTextToken
        ]);
    }

    public function logout(Request $request)
    {
        $request->user()->currentAccessToken()->delete();

        return response()->json([
            'message' => 'Logged out successfully'
        ]);
    }

    public function me(Request $request)
    {
        $user = clone $request->user();
        if ($user->role === 'student') {
            $user->profile = DB::table('child_profiles')->where('user_id', $user->id)->first();
            $user->progress = DB::table('progress')->where('user_id', $user->id)->first();
        }
        return response()->json($user);
    }
}
