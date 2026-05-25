# Same as run-tests.ps1 but against JSONPlaceholder API (may have timeouts)
& (Join-Path $PSScriptRoot 'run-tests.ps1') -Api
