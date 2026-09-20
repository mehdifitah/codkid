<?php

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;
use App\Http\Controllers\LevelController;
use App\Http\Controllers\LessonController;
use App\Http\Controllers\ChallengeController;
use App\Http\Controllers\ProgressController;
use App\Http\Controllers\AuthController;

Route::post('/register', [AuthController::class, 'register']);
Route::post('/login', [AuthController::class, 'login']);

Route::middleware('auth:sanctum')->group(function () {
    Route::post('/logout', [AuthController::class, 'logout']);
    Route::get('/me', [AuthController::class, 'me']);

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
    
    Route::get('/progress', [ProgressController::class, 'getProgress']);
    Route::get('/achievements', [ProgressController::class, 'getAchievements']);

    // Code Games
    Route::get('/code-games/{game_key}/progress', [\App\Http\Controllers\CodeGameController::class, 'getProgress']);
    Route::post('/code-games/{game_key}/levels/{level_id}/complete', [\App\Http\Controllers\CodeGameController::class, 'completeLevel']);

    // Teacher endpoints
    Route::get('/teacher/students', [\App\Http\Controllers\TeacherController::class, 'getStudents']);
    Route::get('/teacher/students/{id}', [\App\Http\Controllers\TeacherController::class, 'getStudentDetails']);

    // Admin endpoints
    Route::get('/admin/stats', [\App\Http\Controllers\AdminController::class, 'getStats']);
    Route::get('/admin/users', [\App\Http\Controllers\AdminController::class, 'getUsers']);
    Route::post('/admin/users', [\App\Http\Controllers\AdminController::class, 'storeUser']);
    Route::put('/admin/users/{id}', [\App\Http\Controllers\AdminController::class, 'updateUser']);
    Route::delete('/admin/users/{id}', [\App\Http\Controllers\AdminController::class, 'destroyUser']);
});
