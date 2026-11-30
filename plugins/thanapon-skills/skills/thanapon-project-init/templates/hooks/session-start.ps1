# session-start: reports git status and points to the relevant docs.
$root = $env:CLAUDE_PROJECT_DIR
if (-not $root) { $root = (Get-Location).Path }
Set-Location -LiteralPath $root

$changed = ''
$branch = (git branch --show-current 2>$null)
if ($branch) {
    Write-Output "branch: $branch"
    $last = (git log -1 --pretty='%h %s' 2>$null)
    if ($last) { Write-Output "last commit: $last" }
    $changed = (git diff --name-only HEAD~1 2>$null) -join "`n"
}

$rules = @(
    @('test|spec', 'TESTING.md'),
    @('dockerfile|k8s|deploy', 'DEPLOYMENT.md'),
    @('api|routes', 'API.md'),
    @('prisma|migrations|schema', 'DATABASE.md')
)
foreach ($r in $rules) {
    if ($changed -match $r[0] -and (Test-Path -LiteralPath (Join-Path 'docs' $r[1]))) {
        Write-Output ("suggested doc: docs/" + $r[1])
    }
}
if ($changed -match 'prisma|migrations') {
    Write-Output 'warning: database changes detected, review migrations before deploying'
}

if (Test-Path -LiteralPath '.env.production') {
    Write-Output 'environment: production config present. Changes need PR review'
} elseif (Test-Path -LiteralPath '.env.staging') {
    Write-Output 'environment: staging config present. Test migrations on staging first, back up before deletes'
} else {
    Write-Output 'environment: development'
}
exit 0
