# Reload PATH in the current PowerShell session (after installing k6)
$env:Path = [System.Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' +
            [System.Environment]::GetEnvironmentVariable('Path', 'User')

if (Get-Command k6 -ErrorAction SilentlyContinue) {
    k6 version
} elseif (Test-Path 'C:\Program Files\k6\k6.exe') {
    & 'C:\Program Files\k6\k6.exe' version
} else {
    Write-Host 'k6 is still not found. Run: winget install GrafanaLabs.k6 -e'
}
