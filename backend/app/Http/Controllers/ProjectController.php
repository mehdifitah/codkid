<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Models\Project;
use Illuminate\Support\Facades\DB;

class ProjectController extends Controller
{
    public function index(Request $request)
    {
        $projects = Project::where('user_id', $request->user()->id)->get();
        return response()->json($projects);
    }

    public function store(Request $request)
    {
        $request->validate([
            'title' => 'required|string|max:255',
            'description' => 'nullable|string|max:2000',
            'project_type' => 'nullable|string|in:blank,free,story,drawing,maze'
        ]);

        $project = Project::create([
            'user_id' => $request->user()->id,
            'title' => $request->title,
            'description' => $request->description,
            'project_type' => $request->project_type ?? 'blank',
            'is_public' => false,
        ]);

        // Create empty initial block data
        DB::table('project_blocks')->insert([
            'project_id' => $project->id,
            'blocks_data' => '{}',
            'created_at' => now(),
            'updated_at' => now(),
        ]);

        // Award 'Creator' achievement if it's their first project
        $this->awardCreatorAchievement($request->user()->id);

        return response()->json($project, 201);
    }

    public function show(Request $request, $id)
    {
        $project = Project::where('id', $id)->where('user_id', $request->user()->id)->firstOrFail();
        $blocks = DB::table('project_blocks')->where('project_id', $project->id)->orderBy('id', 'desc')->first();
        
        $project->blocks_data = $blocks ? $blocks->blocks_data : '{}';
        
        return response()->json($project);
    }

    public function update(Request $request, $id)
    {
        $request->validate([
            'blocks_data' => 'nullable|string|max:2000000',
            'title' => 'nullable|string|max:255'
        ]);

        $project = Project::where('id', $id)->where('user_id', $request->user()->id)->firstOrFail();
        
        if ($request->has('title')) {
            $project->title = $request->title;
            $project->save();
        }
        
        if ($request->has('blocks_data')) {

        // Update or insert blocks
        $existing = DB::table('project_blocks')->where('project_id', $project->id)->first();
        if ($existing) {
            DB::table('project_blocks')
                ->where('id', $existing->id)
                ->update([
                    'blocks_data' => $request->blocks_data,
                    'updated_at' => now()
                ]);
        } else {
            DB::table('project_blocks')->insert([
                'project_id' => $project->id,
                'blocks_data' => $request->blocks_data,
                'created_at' => now(),
                'updated_at' => now(),
            ]);
        }
        }

        return response()->json(['message' => 'Project saved successfully']);
    }

        public function destroy(Request $request, $id)
    {
        $project = Project::where('id', $id)->where('user_id', $request->user()->id)->firstOrFail();
        $project->delete();
        return response()->json(['message' => 'Project deleted']);
    }

    private function awardCreatorAchievement($userId) {
        $ach = DB::table('achievements')->where('name', 'Creator')->first();
        if ($ach) {
            $exists = DB::table('user_achievements')
                ->where('user_id', $userId)
                ->where('achievement_id', $ach->id)
                ->exists();
            if (!$exists) {
                DB::table('user_achievements')->insert([
                    'user_id' => $userId,
                    'achievement_id' => $ach->id,
                    'created_at' => now(),
                    'updated_at' => now()
                ]);
            }
        }
    }
}
