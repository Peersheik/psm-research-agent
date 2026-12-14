# FirstSelfie PSM documentary skills installer (Windows PowerShell)
# Installs psm-ideation-agent, psm-research-agent, psm-script-agent and psm-documentary
# into ~/.claude/skills so /psm-... works in every Claude Code project.
# Re-run any time to update. Older copies are moved to ~/.claude/skills/_archive, never deleted.

$ErrorActionPreference = "Stop"
$skills  = @("psm-ideation-agent", "psm-research-agent", "psm-script-agent", "psm-documentary")
$base    = Join-Path $HOME ".claude\skills"
$archive = Join-Path $base ("_archive\" + (Get-Date -Format "yyyyMMdd-HHmmss"))
$tmp     = Join-Path $env:TEMP ("psm-" + [guid]::NewGuid())

git clone --depth 1 https://github.com/Peersheik/psm-research-agent.git $tmp
if ($LASTEXITCODE -ne 0) { throw "git clone failed - check your internet connection and that git is installed" }
New-Item -ItemType Directory -Force $base | Out-Null

foreach ($s in $skills) {
    $src  = Join-Path $tmp "skills\$s"
    $dest = Join-Path $base $s
    if (-not (Test-Path $src)) { throw "Missing $s in the download" }
    if (Test-Path $dest) {
        New-Item -ItemType Directory -Force $archive | Out-Null
        Move-Item $dest (Join-Path $archive $s)
    }
    Copy-Item -Recurse $src $dest
    Write-Host "Installed $s"
}
Remove-Item -Recurse -Force $tmp

# yt-dlp is used by the ideation competition check
$ErrorActionPreference = "Continue"
$py = Get-Command python -ErrorAction SilentlyContinue
if ($py) {
    & python -c "import yt_dlp" *> $null
    if ($LASTEXITCODE -ne 0) { Write-Host "Optional: run 'python -m pip install --user yt-dlp' for YouTube view counts." }
} else {
    Write-Host "Optional: install Python and yt-dlp for YouTube view counts."
}

if (Test-Path $archive) { Write-Host "Older versions moved to $archive" }
Write-Host "Done. Restart Claude Code, then type /psm-documentary <topic> (or /psm-ideation-agent, /psm-research-agent, /psm-script-agent)."
