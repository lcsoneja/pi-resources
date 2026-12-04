<#
  install.ps1 - install Pi resources from this repo into the local Pi agent directory.
  Usage: .\scripts\install.ps1 [-Minimal] [-Force] [-DryRun] [-NoPackages]
#>
param(
  [switch]$Minimal,
  [switch]$Force,
  [switch]$DryRun,
  [switch]$NoPackages
)

$ErrorActionPreference = 'Stop'
$repo  = Split-Path -Parent $PSScriptRoot
$agent = if ($env:PI_CODING_AGENT_DIR) { $env:PI_CODING_AGENT_DIR } else { Join-Path $env:USERPROFILE '.pi\agent' }
$shared = Join-Path $env:USERPROFILE '.agents\skills'

function Run([string]$cmd) { if ($DryRun) { Write-Host "  [dry] $cmd" } else { Invoke-Expression $cmd } }

Write-Host "Pi resources installer"
Write-Host "  repo:  $repo"
Write-Host "  agent: $agent"
Write-Host ("  mode:  " + $(if ($Minimal) { 'minimal' } else { 'full' }))

foreach ($d in 'skills', 'prompts', 'extensions') { New-Item -ItemType Directory -Force -Path (Join-Path $agent $d) | Out-Null }

Write-Host "`n1/4 skills"
Get-ChildItem (Join-Path $repo 'skills\user') -Directory -ErrorAction SilentlyContinue | ForEach-Object {
  $target = Join-Path $agent ('skills\' + $_.Name)
  if ((Test-Path $target) -and -not $Force) { Write-Host "  skip (exists): $($_.Name)"; return }
  if (Test-Path $target) { Remove-Item $target -Recurse -Force }
  Run "Copy-Item '$($_.FullName)' '$target' -Recurse -Force"
}
if (-not $Minimal) {
  New-Item -ItemType Directory -Force -Path $shared | Out-Null
  Get-ChildItem (Join-Path $repo 'skills\shared') -Directory -ErrorAction SilentlyContinue | ForEach-Object {
    $target = Join-Path $shared $_.Name
    if ((Test-Path $target) -and -not $Force) { return }
    if (Test-Path $target) { Remove-Item $target -Recurse -Force }
    Run "Copy-Item '$($_.FullName)' '$target' -Recurse -Force"
  }
}

Write-Host "`n2/4 prompts"
Get-ChildItem (Join-Path $repo 'prompts') -File -ErrorAction SilentlyContinue | ForEach-Object {
  $target = Join-Path $agent ('prompts\' + $_.Name)
  if ((Test-Path $target) -and -not $Force) { return }
  Run "Copy-Item '$($_.FullName)' '$target' -Force"
}

Write-Host "`n3/4 extensions"
Get-ChildItem (Join-Path $repo 'extensions') -File -Include *.ts, *.js -ErrorAction SilentlyContinue | ForEach-Object {
  Run "Copy-Item '$($_.FullName)' (Join-Path '$agent' 'extensions\$($_.Name)') -Force"
}

Write-Host "`n4/4 config"
$agentsTarget = Join-Path $agent 'AGENTS.md'
if ((Test-Path $agentsTarget) -and -not $Force) {
  Write-Host "  AGENTS.md exists - left untouched (use -Force to replace; a backup is made)"
} else {
  if (Test-Path $agentsTarget) { Copy-Item $agentsTarget "$agentsTarget.bak-$(Get-Date -Format yyyyMMddHHmmss)" -Force }
  Run "Copy-Item (Join-Path '$repo' 'config\AGENTS.user.md') '$agentsTarget' -Force"
}
Write-Host "  settings.live.json / fabric.live.json are reference copies: merge by hand (project .pi/ wins)."

if (-not $NoPackages) {
  Write-Host "`npackages"
  if ($Minimal) {
    'npm:pi-fabric', 'npm:pi-memory', 'npm:pi-t-plan', 'npm:pi-web-access', 'npm:pi-lens', 'npm:pi-subagents' |
      ForEach-Object { Run "pi install $_" }
  } else {
    $pkgs = Select-String -Path (Join-Path $repo 'packages.txt') -Pattern 'npm:[^ ]+' -AllMatches |
      ForEach-Object { $_.Matches.Value } | Sort-Object -Unique
    foreach ($p in $pkgs) { Run "pi install $p" }
  }
}

Write-Host "`ndone"
Write-Host "Next: run 'pi', then /login (keys are per machine and are NOT in this repo). /reload in an open session."
