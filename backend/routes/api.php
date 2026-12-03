<?php

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;
use App\Http\Controllers\LevelController;
use App\Http\Controllers\LessonController;
use App\Http\Controllers\ChallengeController;
use App\Http\Controllers\ProgressController;
use App\Http\Controllers\AuthController;

Route::post('/register', [AuthController::class, 'register'])->middleware('throttle:10,1');
Route::post('/login', [AuthController::class, 'login'])->middleware('throttle:20,1');
Route::post('/forgot-password', [\App\Http\Controllers\PasswordResetController::class, 'forgotPassword'])->middleware('throttle:10,1');
Route::post('/reset-password', [\App\Http\Controllers\PasswordResetController::class, 'resetPassword'])->middleware('throttle:10,1');

Route::get('/certificates/verify/{identifier}', [\App\Http\Controllers\CertificateController::class, 'verify'])->middleware('throttle:30,1');

Route::middleware('auth:sanctum')->group(function () {
    Route::post('/logout', [AuthController::class, 'logout']);
    Route::get('/me', [AuthController::class, 'me']);
    Route::get('/user', [AuthController::class, 'me']);

    // Learning Journey & Certificates
    Route::get('/journey', [\App\Http\Controllers\JourneyController::class, 'show']);
    Route::post('/certificates/claim', [\App\Http\Controllers\CertificateController::class, 'claim']);
    Route::get('/certificates/my-certificate', [\App\Http\Controllers\CertificateController::class, 'myCertificate']);
    Route::get('/certificates/{id}/download', [\App\Http\Controllers\CertificateController::class, 'downloadPdf']);
    Route::post('/demo/reset', [\App\Http\Controllers\DemoController::class, 'reset']);

    // Student pages endpoints
    Route::get('/levels', [LevelController::class, 'index']);
    Route::get('/levels/{id}', [LevelController::class, 'show']);
    Route::get('/lessons/{id}', [LessonController::class, 'show']);
    Route::post('/lessons/{id}/complete', [LessonController::class, 'complete']);
    
    Route::get('/challenges', [ChallengeController::class, 'index']);
    Route::get('/challenges/{id}', [ChallengeController::class, 'show']);
    Route::post('/challenges/{id}/attempts', [ChallengeController::class, 'submitAttempt']);
    
    Route::get('/projects', [\App\Http\Controllers\ProjectController::class, 'index']);
    Route::post('/projects', [\App\Http\Controllers\ProjectController::class, 'store']);
    Route::get('/projects/{id}', [\App\Http\Controllers\ProjectController::class, 'show']);
    Route::put('/projects/{id}', [\App\Http\Controllers\ProjectController::class, 'update']);
    Route::delete('/projects/{id}', [\App\Http\Controllers\ProjectController::class, 'destroy']);
    
    Route::get('/progress', [ProgressController::class, 'getProgress']);
    Route::get('/achievements', [ProgressController::class, 'getAchievements']);

    // Code Games
    Route::get('/code-games/{game_key}/progress', [\App\Http\Controllers\CodeGameController::class, 'getProgress']);
    Route::post('/code-games/{game_key}/levels/{level_id}/complete', [\App\Http\Controllers\CodeGameController::class, 'completeLevel']);

    // Teacher endpoints
    Route::get('/teacher/students', [\App\Http\Controllers\TeacherController::class, 'getStudents']);
    Route::get('/teacher/students/{id}', [\App\Http\Controllers\TeacherController::class, 'getStudentDetails']);

    // Admin endpoints (enforced by RoleMiddleware + controller check)
    Route::middleware('role:admin')->prefix('admin')->group(function () {
        Route::get('/stats', [\App\Http\Controllers\AdminController::class, 'getStats']);
        Route::get('/users', [\App\Http\Controllers\AdminController::class, 'getUsers']);
        Route::post('/users', [\App\Http\Controllers\AdminController::class, 'storeUser']);
        Route::put('/users/{id}', [\App\Http\Controllers\AdminController::class, 'updateUser']);
        Route::delete('/users/{id}', [\App\Http\Controllers\AdminController::class, 'destroyUser']);
        Route::get('/journeys', [\App\Http\Controllers\AdminController::class, 'getJourneys']);
        Route::get('/certificates', [\App\Http\Controllers\AdminController::class, 'getCertificates']);
        Route::post('/certificates/{id}/revoke', [\App\Http\Controllers\AdminController::class, 'revokeCertificate']);
    });
});
