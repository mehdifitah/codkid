import codecs

filepath = 'app/Http/Controllers/ProjectController.php'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

old_store = """    public function store(Request $request)
    {
        $request->validate([
            'title' => 'required|string|max:255',
            'description' => 'nullable|string',
        ]);

        $project = Project::create([
            'user_id' => $request->user()->id,
            'title' => $request->title,
            'description' => $request->description,
            'is_public' => false,
        ]);"""

new_store = """    public function store(Request $request)
    {
        $request->validate([
            'title' => 'required|string|max:255',
            'description' => 'nullable|string',
            'project_type' => 'nullable|string'
        ]);

        $project = Project::create([
            'user_id' => $request->user()->id,
            'title' => $request->title,
            'description' => $request->description,
            'project_type' => $request->project_type ?? 'blank',
            'is_public' => false,
        ]);"""

content = content.replace(old_store, new_store)

old_update = """    public function update(Request $request, $id)
    {
        $request->validate([
            'blocks_data' => 'required|string',
        ]);

        $project = Project::where('id', $id)->where('user_id', $request->user()->id)->firstOrFail();"""

new_update = """    public function update(Request $request, $id)
    {
        $request->validate([
            'blocks_data' => 'nullable|string',
            'title' => 'nullable|string|max:255'
        ]);

        $project = Project::where('id', $id)->where('user_id', $request->user()->id)->firstOrFail();
        
        if ($request->has('title')) {
            $project->title = $request->title;
            $project->save();
        }
        
        if ($request->has('blocks_data')) {"""

content = content.replace(old_update, new_update)

old_update_end = """        } else {
            DB::table('project_blocks')->insert([
                'project_id' => $project->id,
                'blocks_data' => $request->blocks_data,
                'created_at' => now(),
                'updated_at' => now(),
            ]);
        }

        return response()->json(['message' => 'Project saved successfully']);
    }"""

new_update_end = """        } else {
            DB::table('project_blocks')->insert([
                'project_id' => $project->id,
                'blocks_data' => $request->blocks_data,
                'created_at' => now(),
                'updated_at' => now(),
            ]);
        }
        }

        return response()->json(['message' => 'Project saved successfully']);
    }"""

content = content.replace(old_update_end, new_update_end)

# Also add a destroy method! The prompt requires delete.
delete_method = """    public function destroy(Request $request, $id)
    {
        $project = Project::where('id', $id)->where('user_id', $request->user()->id)->firstOrFail();
        $project->delete();
        return response()->json(['message' => 'Project deleted']);
    }
"""

if "public function destroy" not in content:
    content = content.replace("private function awardCreatorAchievement", delete_method + "\n    private function awardCreatorAchievement")

with codecs.open(filepath, 'w', 'utf-8') as f:
    f.write(content)
print("Updated ProjectController!")
