<?php
/**
 * CodeKid: read-only schema inventory for supervisor verification.
 * Run inside the Laravel backend directory or pass this script's path from the project root.
 * Does not change records, read passwords, or output personal account information.
 */

declare(strict_types=1);

$backend = getenv('CODEKID_BACKEND_PATH') ?: getcwd();
$backend = rtrim($backend, "\\/");
$autoload = $backend . DIRECTORY_SEPARATOR . 'vendor' . DIRECTORY_SEPARATOR . 'autoload.php';
$bootstrap = $backend . DIRECTORY_SEPARATOR . 'bootstrap' . DIRECTORY_SEPARATOR . 'app.php';
if (!is_file($autoload) || !is_file($bootstrap)) {
    fwrite(STDERR, "Laravel backend not found. Set CODEKID_BACKEND_PATH to the folder with artisan and vendor.\n");
    exit(2);
}
require $autoload;
$app = require $bootstrap;
$app->make(\Illuminate\Contracts\Console\Kernel::class)->bootstrap();

$schema = \Illuminate\Support\Facades\Schema::getFacadeRoot();
$db = \Illuminate\Support\Facades\DB::getFacadeRoot();
$tables = [
    'users', 'child_profiles', 'levels', 'lessons', 'challenges',
    'challenge_attempts', 'projects', 'project_blocks', 'progress',
    'achievements', 'user_achievements', 'certificates', 'code_game_progress',
];
$report = [
    'collected_at_utc' => gmdate('Y-m-d\TH:i:s\Z'),
    'connection_driver' => $db->connection()->getDriverName(),
    'tables' => [],
];
foreach ($tables as $name) {
    try {
        if (!\Illuminate\Support\Facades\Schema::hasTable($name)) {
            $report['tables'][$name] = ['exists' => false];
            continue;
        }
        $s = ['exists' => true, 'columns' => [], 'indexes' => [], 'foreign_keys' => []];
        if (method_exists($schema, 'getColumns')) {
            foreach (\Illuminate\Support\Facades\Schema::getColumns($name) as $col) {
                // Strictly metadata: no table values, email addresses, password hashes or API tokens.
                $s['columns'][] = [
                    'name' => $col['name'] ?? null,
                    'type' => $col['type_name'] ?? $col['type'] ?? null,
                    'nullable' => $col['nullable'] ?? null,
                    'auto_increment' => $col['auto_increment'] ?? null,
                ];
            }
        }
        if (method_exists($schema, 'getIndexes')) {
            foreach (\Illuminate\Support\Facades\Schema::getIndexes($name) as $idx) {
                $s['indexes'][] = [
                    'name' => $idx['name'] ?? null,
                    'columns' => $idx['columns'] ?? [],
                    'unique' => $idx['unique'] ?? null,
                    'primary' => $idx['primary'] ?? null,
                ];
            }
        }
        if (method_exists($schema, 'getForeignKeys')) {
            foreach (\Illuminate\Support\Facades\Schema::getForeignKeys($name) as $fk) {
                $s['foreign_keys'][] = [
                    'name' => $fk['name'] ?? null,
                    'columns' => $fk['columns'] ?? [],
                    'foreign_table' => $fk['foreign_table'] ?? null,
                    'foreign_columns' => $fk['foreign_columns'] ?? [],
                    'on_delete' => $fk['on_delete'] ?? null,
                    'on_update' => $fk['on_update'] ?? null,
                ];
            }
        }
        $report['tables'][$name] = $s;
    } catch (\Throwable $e) {
        // Avoid dumping credential-bearing stack traces.
        $report['tables'][$name] = ['error_type' => get_class($e), 'message' => 'Schema inspection failed; check local Laravel database connection.'];
    }
}
try {
    // Aggregated role counts only; no PII. Does not delete/modify legacy users.
    if (\Illuminate\Support\Facades\Schema::hasTable('users') && \Illuminate\Support\Facades\Schema::hasColumn('users', 'role')) {
        $report['role_counts'] = $db->table('users')->select('role')->selectRaw('COUNT(*) as records')->groupBy('role')->get()->all();
    }
} catch (\Throwable $e) {
    $report['role_counts'] = ['status' => 'unavailable'];
}

echo json_encode($report, JSON_PRETTY_PRINT | JSON_UNESCAPED_SLASHES | JSON_INVALID_UTF8_SUBSTITUTE), "\n";
