# FirstSelfie PSM documentary skills installer (Windows PowerShell)
# Installs psm-ideation-agent, psm-research-agent, psm-script-agent and psm-documentary
# into ~/.claude/skills so /psm-... works in every Claude Code project.
# Works with or without git. Re-run any time to update.
# Older copies are moved to ~/.claude/skills/_archive, never deleted.

$ErrorActionPreference = "Stop"
$skills  = @("psm-ideation-agent", "psm-research-agent", "psm-script-agent", "psm-documentary")
$base    = Join-Path $HOME ".claude\skills"
$archive = Join-Path $base ("_archive\" + (Get-Date -Format "yyyyMMdd-HHmmss"))
$tmp     = Join-Path $env:TEMP ("psm-" + [guid]::NewGuid())
$repo    = "https://github.com/Peersheik/psm-research-agent"
New-Item -ItemType Directory -Force $tmp | Out-Null

# Download: git if available, otherwise the GitHub zip (no git needed)
$src = $null
$git = Get-Command git -ErrorAction SilentlyContinue
if ($git -and -not $env:PSM_FORCE_ZIP) {
    $ErrorActionPreference = "Continue"
    & git clone --depth 1 "$repo.git" (Join-Path $tmp "repo") 2>&1 | Out-Null
    $ErrorActionPreference = "Stop"
    if ($LASTEXITCODE -eq 0) { $src = Join-Path $tmp "repo" }
}
if (-not $src) {
    Write-Host "Downloading zip from GitHub..."
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    $zip = Join-Path $tmp "repo.zip"
    Invoke-WebRequest "$repo/archive/refs/heads/main.zip" -OutFile $zip -UseBasicParsing
    Expand-Archive $zip -DestinationPath $tmp -Force
    $src = Join-Path $tmp "psm-research-agent-main"
}

New-Item -ItemType Directory -Force $base | Out-Null
foreach ($s in $skills) {
    $from = Join-Path $src "skills\$s"
    $dest = Join-Path $base $s
    if (-not (Test-Path $from)) { throw "Missing $s in the download" }
    if (Test-Path $dest) {
        New-Item -ItemType Directory -Force $archive | Out-Null
        Move-Item $dest (Join-Path $archive $s)
    }
    Copy-Item -Recurse $from $dest
    Write-Host "Installed $s"
}
Remove-Item -Recurse -Force $tmp

# yt-dlp is optional: it gives the ideation stage real YouTube view counts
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
