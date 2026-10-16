import codecs

filepath = 'routes/api.php'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

old_route = "Route::put('/projects/{id}', [\App\Http\Controllers\ProjectController::class, 'update']);"
new_route = "Route::put('/projects/{id}', [\App\Http\Controllers\ProjectController::class, 'update']);\n    Route::delete('/projects/{id}', [\App\Http\Controllers\ProjectController::class, 'destroy']);"

if "Route::delete('/projects/{id}'" not in content:
    content = content.replace(old_route, new_route)
    with codecs.open(filepath, 'w', 'utf-8') as f:
        f.write(content)
    print("Added DELETE route!")
