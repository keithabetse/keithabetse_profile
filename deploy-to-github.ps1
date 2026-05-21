param(
    [Parameter(Mandatory=$true)]
    [string]$RepoUrl
)

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    Write-Error "Git is not installed or not available on PATH. Install Git and rerun this script."
    exit 1
}

Write-Host "Initializing git repository..."
git init

git add .

if (-not (git diff --cached --quiet)) {
    git commit -m "Ready for Render deployment"
} else {
    Write-Host "No changes to commit."
}

git branch -M main

git remote remove origin 2>$null

git remote add origin $RepoUrl

git push -u origin main

Write-Host "Repository pushed to $RepoUrl"
