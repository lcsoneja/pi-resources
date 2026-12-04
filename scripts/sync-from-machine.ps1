<#
  sync-from-machine.ps1 - refresh this repo from the live Pi installation.
  Copies skills, extensions, prompts and config, strips noise, re-runs a secret scan, then stops.
  It never commits or pushes; review 'git diff' first.
#>
param([switch]$IncludeSharedSkills)

$ErrorActionPreference = 'Stop'
$repo  = Split-Path -Parent $PSScriptRoot
$agent = if ($env:PI_CODING_AGENT_DIR) { $env:PI_CODING_AGENT_DIR } else { Join-Path $env:USERPROFILE '.pi\agent' }
$shared = Join-Path $env:USERPROFILE '.agents\skills'

Write-Host "Syncing from $agent"
foreach ($pair in @(@('skills', 'skills\user'), @('extensions', 'extensions'), @('prompts', 'prompts'))) {
  $src = Join-Path $agent $pair[0]
  $dst = Join-Path $repo $pair[1]
  if (Test-Path $src) {
    New-Item -ItemType Directory -Force -Path $dst | Out-Null
    robocopy $src $dst /E /NFL /NDL /NJH /NJS /NP /XD node_modules /XF *.log *.jsonl *.bak *.bak-* *.backup* | Out-Null
    Write-Host "  copied $($pair[0])"
  }
}
if ($IncludeSharedSkills -and (Test-Path $shared)) {
  $dst = Join-Path $repo 'skills\shared'
  New-Item -ItemType Directory -Force -Path $dst | Out-Null
  robocopy $shared $dst /E /NFL /NDL /NJH /NJS /NP /XD node_modules .git | Out-Null
  Write-Host "  copied shared skills"
}

foreach ($f in @(@('settings.json', 'config\settings.live.json'), @('AGENTS.md', 'config\AGENTS.user.md'), @('fabric.json', 'config\fabric.live.json'))) {
  $src = Join-Path $agent $f[0]
  if (Test-Path $src) { Copy-Item $src (Join-Path $repo $f[1]) -Force; Write-Host "  copied $($f[0])" }
}
pi list 2>&1 | Out-File (Join-Path $repo 'packages.txt') -Encoding utf8

Write-Host "`nsecret scan"
$hits = Select-String -Path (Get-ChildItem $repo -Recurse -File -Include *.json, *.md, *.txt, *.ts).FullName `
  -Pattern 'sk-[A-Za-z0-9]{16,}|AIza[0-9A-Za-z_-]{30,}|gh[pousr]_[A-Za-z0-9]{20,}' -List -ErrorAction SilentlyContinue
if ($hits) { $hits | ForEach-Object { Write-Warning "possible secret: $($_.Path):$($_.LineNumber)" }; exit 1 }
Write-Host "  clean"

Write-Host "`nDone. Review with: git -C '$repo' status"
