# Lab 8: run both k6 load scenarios (local static by default; -Api for JSONPlaceholder)
param(
    [switch]$Api
)

Set-Location $PSScriptRoot
$ErrorActionPreference = 'Stop'

$env:Path = [System.Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' +
            [System.Environment]::GetEnvironmentVariable('Path', 'User')

$k6Exe = 'C:\Program Files\k6\k6.exe'
if (Get-Command k6 -ErrorAction SilentlyContinue) {
    $k6 = 'k6'
} elseif (Test-Path $k6Exe) {
    $k6 = $k6Exe
} else {
    Write-Host 'k6 not found. Install: winget install GrafanaLabs.k6 -e'
    exit 1
}

function Test-ServerReady {
    try {
        $r = Invoke-WebRequest -Uri 'http://127.0.0.1:8080/index.html' -UseBasicParsing -TimeoutSec 5
        return $r.StatusCode -eq 200
    } catch {
        return $false
    }
}

function Stop-ListenerOnPort([int]$Port) {
    Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue |
        ForEach-Object {
            Stop-Process -Id $_.OwningProcess -Force -ErrorAction SilentlyContinue
        }
    Start-Sleep -Milliseconds 500
}

function Get-PythonCommand {
    if (Get-Command python -ErrorAction SilentlyContinue) { return 'python' }
    if (Get-Command py -ErrorAction SilentlyContinue) { return 'py' }
    throw 'Python not found. Install Python 3 to run local static server.'
}

function Start-LocalStaticServer {
    if (Test-ServerReady) {
        Write-Host 'Local server OK: http://127.0.0.1:8080/' -ForegroundColor DarkGray
        return $null
    }

    Stop-ListenerOnPort 8080
    $python = Get-PythonCommand
    Write-Host 'Starting local server on http://127.0.0.1:8080/ ...' -ForegroundColor DarkGray

    $serverScript = Join-Path $PSScriptRoot 'scripts\local_server.py'
    $proc = Start-Process -FilePath (Get-Command $python).Source `
        -ArgumentList $serverScript `
        -WorkingDirectory $PSScriptRoot `
        -PassThru -WindowStyle Hidden

    $deadline = (Get-Date).AddSeconds(15)
    while ((Get-Date) -lt $deadline) {
        if ($proc.HasExited) {
            throw "local_server.py exited early (code $($proc.ExitCode))"
        }
        if (Test-ServerReady) {
            Write-Host 'Local server is ready.' -ForegroundColor DarkGray
            return $proc
        }
        Start-Sleep -Milliseconds 400
    }

    if (-not $proc.HasExited) { $proc.Kill() }
    throw 'Could not start local_server.py on port 8080'
}

function Invoke-K6Scenario {
    param(
        [int]$Vus,
        [string]$Duration,
        [string]$Script,
        [string]$LogFile
    )
    Write-Host ''
    Write-Host "=== $Vus VUs, $Duration ($Script) ===" -ForegroundColor Cyan
    $prev = $ErrorActionPreference
    $ErrorActionPreference = 'Continue'
    & $k6 run --vus $Vus --duration $Duration $Script 2>&1 | Tee-Object -FilePath $LogFile
    $exitCode = $LASTEXITCODE
    $ErrorActionPreference = $prev
    if ($exitCode -ne 0) {
        Write-Host "Note: k6 exit code $exitCode (often thresholds; see log and summary JSON)" -ForegroundColor Yellow
    }
}

New-Item -ItemType Directory -Force -Path results | Out-Null

$serverProc = $null
$script = 'scripts/load_get.js'
$prefix = 'api'

if ($Api) {
    Write-Host 'Mode: external API (jsonplaceholder) - may timeout on slow network' -ForegroundColor Yellow
    Write-Host 'For stable run without -Api use local static page.' -ForegroundColor Yellow
} else {
    $serverProc = Start-LocalStaticServer
    $script = 'scripts/load_static.js'
    $prefix = 'static'
}

try {
    Invoke-K6Scenario -Vus 10 -Duration '30s' -Script $script -LogFile "results/run_${prefix}_10vu_30s.txt"
    if (-not $Api -and $serverProc -and -not (Test-ServerReady)) {
        Write-Host 'Restarting local server after scenario 1...' -ForegroundColor Yellow
        if (-not $serverProc.HasExited) { $serverProc.Kill() }
        $serverProc = Start-LocalStaticServer
    }
    Invoke-K6Scenario -Vus 50 -Duration '10s' -Script $script -LogFile "results/run_${prefix}_50vu_10s.txt"
} finally {
    if ($serverProc -and -not $serverProc.HasExited) {
        $serverProc.Kill()
        $null = $serverProc.WaitForExit(3000)
        Write-Host 'Local server stopped.' -ForegroundColor DarkGray
    }
}

Write-Host ''
Write-Host "Done. k6: $k6" -ForegroundColor Green
Write-Host 'Logs: results/run_*.txt | JSON: results/summary_*.json' -ForegroundColor Green
