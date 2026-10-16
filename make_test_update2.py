import codecs

content = r"""<?php
try {
    $request = new \Illuminate\Http\Request();
    $request->merge(['blocks_data' => '{"some": "data"}', 'title' => 'Updated Title']);
    $request->setUserResolver(function() { return App\Models\User::find(5); });

    $controller = new App\Http\Controllers\ProjectController();
    $response = $controller->update($request, 1);
    
    echo "Update response: " . $response->getContent();
} catch(\Exception $e) {
    echo "Update Error: " . $e->getMessage() . " at " . $e->getFile() . ":" . $e->getLine();
}
"""
with codecs.open('backend/test_update.php', 'w', 'utf-8') as f:
    f.write(content)
