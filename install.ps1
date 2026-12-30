param([string]$Target="$HOME\.agents\skills")
$ErrorActionPreference='Stop'
New-Item -ItemType Directory -Force $Target | Out-Null
$backup = "$Target-backup-$(Get-Date -Format yyyyMMddHHmmss)"
foreach ($skill in Get-ChildItem "$PSScriptRoot\skills" -Directory) {
  $dest = Join-Path $Target $skill.Name
  if (Test-Path -LiteralPath $dest) {
    $item = Get-Item -LiteralPath $dest
    if ($item.LinkType -eq 'Junction' -and $item.Target -contains $skill.FullName) { continue }
    if ($item.LinkType) { throw "Existing link at $dest" }
    git diff --quiet --no-index -- $dest $skill.FullName
    if ($LASTEXITCODE -ne 0) { throw "Existing skill differs at $dest. Review before installing." }
    New-Item -ItemType Directory -Force $backup | Out-Null
    Move-Item -LiteralPath $dest -Destination $backup
  }
  try { New-Item -ItemType Junction -Path $dest -Target $skill.FullName | Out-Null }
  catch {
    $old=Join-Path $backup $skill.Name
    if (Test-Path $old) { Move-Item -LiteralPath $old -Destination $dest }
    throw
  }
}
Write-Host "Skills linked. Restart Codex."
