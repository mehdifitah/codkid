import codecs

content = """<?php
try {
    $p = App\Models\Project::create(['user_id'=>5, 'title'=>'Test', 'description'=>'Desc', 'project_type'=>'maze', 'is_public'=>false]);
    echo 'Success: ' . $p->id;
} catch(\Exception $e) {
    echo 'Error: ' . $e->getMessage();
}
"""
with codecs.open('backend/test.php', 'w', 'utf-8') as f:
    f.write(content)
