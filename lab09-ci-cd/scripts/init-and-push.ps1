param(
    [Parameter(Mandatory = $true)]
    [string]$GitHubUser,
    [Parameter(Mandatory = $true)]
    [string]$RepoName
)

$ErrorActionPreference = 'Stop'
$root = Resolve-Path (Join-Path $PSScriptRoot '..\..')
Set-Location $root

if (-not (Test-Path '.git')) {
    git init
    git add .
    git commit -m "Add software testing labs with GitHub Actions CI"
    git branch -M main
}

$remote = "https://github.com/$GitHubUser/$RepoName.git"
$existing = git remote get-url origin 2>$null
if ($LASTEXITCODE -ne 0) {
    git remote add origin $remote
} else {
    git remote set-url origin $remote
}

Write-Host "Remote: $remote"
Write-Host 'Create empty public repo on GitHub first, then press Enter to push...'
Read-Host
git push -u origin main
Write-Host 'Open Actions tab on GitHub to verify green checkmark.'
