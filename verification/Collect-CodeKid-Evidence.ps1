<#
Collect real CodeKid schema and test evidence on your OWN Windows laptop.
SAFE DEFAULTS: no migrations are applied and no student records are modified.
Automated backend tests only run if the test environment can be explicitly forced to
SQLite in-memory and phpunit.xml does not point to a non-SQLite connection.
Files remain local. Review output before sharing.

Usage:
  PowerShell -ExecutionPolicy Bypass -File .\Collect-CodeKid-Evidence.ps1 -ProjectRoot "C:\codkid"
#>
param([string]$ProjectRoot = 'C:\codkid')
$ErrorActionPreference = 'Stop'
$stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$out = Join-Path $PSScriptRoot ("CodeKid_Evidence_" + $stamp)
New-Item -Path $out -ItemType Directory -Force | Out-Null
$summary = New-Object System.Collections.ArrayList

function Add-Result([string]$label, [string]$status, [string]$detail) {
  [void]$summary.Add([pscustomobject]@{Check=$label;Status=$status;Detail=$detail})
}
function Run-Logged([string]$label, [scriptblock]$code) {
  $path = Join-Path $out ($label + '.log')
  ("Started local time: " + (Get-Date -Format o)) | Out-File $path -Encoding utf8
  try {
    & $code 2>&1 | Out-File -FilePath $path -Append -Encoding utf8
    $exitCode = $LASTEXITCODE
    ("Exit code: " + $exitCode) | Out-File $path -Append -Encoding utf8
    Add-Result $label $(if ($exitCode -eq 0) {'Command success'} else {'Command failed'}) ("Exit code " + $exitCode)
  } catch {
    ('Command failed: ' + $_.Exception.GetType().Name) | Out-File $path -Append -Encoding utf8
    Add-Result $label 'Could not run' $_.Exception.GetType().Name
  }
}
$backend = if(Test-Path (Join-Path $ProjectRoot 'backend\artisan')) { Join-Path $ProjectRoot 'backend' } elseif(Test-Path (Join-Path $ProjectRoot 'artisan')) { $ProjectRoot } else { $null }
$frontend = if(Test-Path (Join-Path $ProjectRoot 'frontend\package.json')) { Join-Path $ProjectRoot 'frontend' } elseif(Test-Path (Join-Path $ProjectRoot 'package.json')) { $ProjectRoot } else { $null }

('Collection local time: '+(Get-Date -Format o)) | Out-File (Join-Path $out 'environment.txt') -Encoding utf8
('Project path: ' + $ProjectRoot) | Out-File (Join-Path $out 'environment.txt') -Append -Encoding utf8
if (Get-Command git -ErrorAction SilentlyContinue) {
  Push-Location $ProjectRoot
  try { ('Git revision: ' + ((git rev-parse HEAD) -join '')) | Out-File (Join-Path $out 'environment.txt') -Append -Encoding utf8 } finally { Pop-Location }
}

if ($backend) {
 Push-Location $backend
 try {
  if (!(Get-Command php -ErrorAction SilentlyContinue)) {Add-Result 'backend' 'SKIPPED' 'php not available';return}
  Run-Logged 'backend_versions' { php -v }
  Run-Logged 'migration_status' { php artisan migrate:status --no-ansi --no-interaction }
  $env:CODEKID_BACKEND_PATH = $backend
  $schemaScript = Join-Path $PSScriptRoot 'inspect_codekid_schema.php'
  # Read only: Laravel schema introspection and an aggregated role count.
  $schemaOut = Join-Path $out 'schema_inventory.json'
  & php $schemaScript 2> (Join-Path $out 'schema_inventory_error.log') | Out-File $schemaOut -Encoding utf8
  Add-Result 'schema_inventory' $(if($LASTEXITCODE -eq 0) {'Collected'} else {'Unable to connect'}) 'Read-only columns, FK, indexes, role counts'
  # Hard safety gate to prevent destructive tests on a real/student database.
  $xmlPath=Join-Path $backend 'phpunit.xml'
  $xml=if(Test-Path $xmlPath){Get-Content $xmlPath -Raw}else{''}
  $dangerousConnection=$xml -match 'name="DB_CONNECTION"\s+value="(?:mysql|mariadb|pgsql|sqlsrv)"'
  $hasTestingXml=Test-Path $xmlPath
  if (!$hasTestingXml -or $dangerousConnection) {
    Add-Result 'PHPUnit' 'SKIPPED (safety)' 'Review phpunit.xml to confirm isolation; no tests executed against a potential live DB.'
  } else {
    $previousEnv = @{}
    foreach($key in @('APP_ENV','DB_CONNECTION','DB_DATABASE')){$previousEnv[$key]=[Environment]::GetEnvironmentVariable($key,'Process')}
    try {
      $env:APP_ENV='testing';$env:DB_CONNECTION='sqlite';$env:DB_DATABASE=':memory:'
      Run-Logged 'PHPUnit_full' {php artisan test --no-ansi}
      Run-Logged 'PHPUnit_security' {php artisan test --no-ansi --filter=SecurityRegressionTest}
    } finally {
      foreach($key in $previousEnv.Keys){[Environment]::SetEnvironmentVariable($key,$previousEnv[$key],'Process')}
    }
  }
 } finally {Pop-Location}
} else {Add-Result 'backend' 'SKIPPED' 'Laravel artisan file not found'}

if ($frontend) {
 Push-Location $frontend
 try {
  if (!(Get-Command npm -ErrorAction SilentlyContinue)){Add-Result 'frontend' 'SKIPPED' 'npm not available'}
  else {
    Run-Logged 'frontend_node' {node --version}
    Run-Logged 'frontend_build' {cmd /c "npm run build 2>&1"}
    if(Test-Path (Join-Path $frontend 'node_modules\.bin\vitest.cmd')){
      Run-Logged 'Vitest_full' { .\node_modules\.bin\vitest.cmd run --reporter=verbose }
    } else { Add-Result 'Vitest_full' 'SKIPPED' 'Vitest not installed locally; no package downloads performed' }
  }
 } finally {Pop-Location}
} else {Add-Result 'frontend' 'SKIPPED' 'frontend package.json not found'}

$summary | ConvertTo-Json -Depth 3 | Out-File (Join-Path $out 'summary.json') -Encoding utf8
$summary | Format-Table -AutoSize | Out-String | Write-Host
Write-Host ('Evidence saved locally in: '+$out)
Write-Host 'Before sharing, inspect all logs for private paths/tokens. No personal records were exported by the schema script.'
Write-Host 'This collector cannot prove manual mobile installation, accessibility, or execution-screen before/after results.'
