<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\User;
use Illuminate\Support\Facades\DB;
use Illuminate\Support\Facades\Hash;
use Illuminate\Support\Facades\RateLimiter;
use Illuminate\Support\Str;
use Illuminate\Validation\ValidationException;
use Illuminate\Validation\Rules\Password;

class PasswordResetController extends Controller
{
    /**
     * Send password reset link / generate secure reset token.
     */
    public function forgotPassword(Request $request)
    {
        $request->validate([
            'email' => 'required|email',
        ]);

        $cleanEmail = strtolower(trim($request->email));
        $throttleKey = 'forgot-password|' . $request->ip() . '|' . $cleanEmail;

        if (RateLimiter::tooManyAttempts($throttleKey, 5)) {
            $seconds = RateLimiter::availableIn($throttleKey);
            return response()->json([
                'message' => "Too many password reset requests. Please try again in {$seconds} seconds.",
            ], 429);
        }

        RateLimiter::hit($throttleKey, 60);

        $user = User::whereRaw('LOWER(email) = ?', [$cleanEmail])->first();

        $plainToken = null;
        if ($user) {
            // Generate a high-entropy, 64-character cryptographic token
            $plainToken = Str::random(64);

            DB::table('password_reset_tokens')->updateOrInsert(
                ['email' => $user->email],
                [
                    'token' => Hash::make($plainToken),
                    'created_at' => now(),
                ]
            );
        }

        $responsePayload = [
            'message' => 'If your email is registered with CodeKid, you will receive password recovery instructions.',
        ];

        // In testing / local environment, provide the token to allow automated verification
        if (app()->environment('local', 'testing') && $plainToken) {
            $responsePayload['test_token'] = $plainToken;
        }

        return response()->json($responsePayload, 200);
    }

    /**
     * Reset user password using verified token.
     */
    public function resetPassword(Request $request)
    {
        $request->validate([
            'token' => 'required|string',
            'email' => 'required|email',
            'password' => [
                'required',
                'string',
                'confirmed',
                Password::min(12)->max(128),
                function ($attribute, $value, $fail) {
                    $commonPasswords = [
                        'password1234', 'password12345', 'password123456', '123456789012', 
                        'qwertyuiop12', 'letmein12345', 'letmein123456', 'passwordpassword',
                        'codekid123456', 'administrator', 'admin1234567'
                    ];
                    if (in_array(strtolower($value), $commonPasswords)) {
                        $fail('The selected password is too common or predictable. Please choose a more unique passphrase.');
                    }
                }
            ],
        ], [
            'password.min' => 'The password must be at least 12 characters long.',
            'password.confirmed' => 'The password confirmation does not match.',
        ]);

        $cleanEmail = strtolower(trim($request->email));
        $throttleKey = 'reset-password|' . $request->ip();

        if (RateLimiter::tooManyAttempts($throttleKey, 10)) {
            $seconds = RateLimiter::availableIn($throttleKey);
            return response()->json([
                'message' => "Too many reset attempts. Please try again in {$seconds} seconds.",
            ], 429);
        }

        RateLimiter::hit($throttleKey, 60);

        $record = DB::table('password_reset_tokens')
            ->whereRaw('LOWER(email) = ?', [$cleanEmail])
            ->first();

        if (!$record) {
            throw ValidationException::withMessages([
                'token' => ['This password reset token is invalid or has already been used.'],
            ]);
        }

        // Enforce 60-minute token expiration
        $createdAt = \Carbon\Carbon::parse($record->created_at);
        if ($createdAt->addMinutes(60)->isPast()) {
            DB::table('password_reset_tokens')->where('email', $record->email)->delete();
            throw ValidationException::withMessages([
                'token' => ['This password reset token has expired. Please request a new reset link.'],
            ]);
        }

        // Validate token hash
        if (!Hash::check($request->token, $record->token)) {
            throw ValidationException::withMessages([
                'token' => ['This password reset token is invalid.'],
            ]);
        }

        $user = User::whereRaw('LOWER(email) = ?', [$cleanEmail])->first();
        if (!$user) {
            throw ValidationException::withMessages([
                'email' => ['No registered account was found with this email address.'],
            ]);
        }

        // Update password with secure hash
        $user->password = Hash::make($request->password);
        $user->save();

        // Single-use token: Delete token immediately after use
        DB::table('password_reset_tokens')->where('email', $record->email)->delete();

        // Invalidate all active Sanctum tokens / sessions (SEC-24)
        $user->tokens()->delete();

        RateLimiter::clear($throttleKey);

        return response()->json([
            'message' => 'Your password has been successfully reset. Please log in with your new password.',
        ], 200);
    }
}
