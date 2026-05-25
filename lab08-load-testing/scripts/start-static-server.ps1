# Local threaded HTTP server for k6 (port 8080)
$root = Join-Path $PSScriptRoot '..'
Set-Location $root
Write-Host 'Server: http://127.0.0.1:8080/ (Ctrl+C to stop)'
python (Join-Path $PSScriptRoot 'local_server.py')
