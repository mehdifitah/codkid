import codecs

content = r"""<?php
try {
    $request = new \Illuminate\Http\Request();
    $request->setUserResolver(function() { return App\Models\User::find(5); });

    $controller = new App\Http\Controllers\ProjectController();
    $response = $controller->show($request, 1);
    
    echo "Show response: " . $response->getContent();
} catch(\Exception $e) {
    echo "Show Error: " . $e->getMessage() . " at " . $e->getFile() . ":" . $e->getLine();
}
"""
with codecs.open('backend/test_show.php', 'w', 'utf-8') as f:
    f.write(content)
