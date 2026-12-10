# Installs /psm-research-agent as a global Claude Code skill (Windows)
$dest = Join-Path $HOME ".claude\skills\psm-research-agent"
$tmp  = Join-Path $env:TEMP ("psm-" + [guid]::NewGuid())
git clone --depth 1 https://github.com/Peersheik/psm-research-agent.git $tmp
if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
New-Item -ItemType Directory -Force (Split-Path $dest) | Out-Null
Copy-Item -Recurse (Join-Path $tmp "skills\psm-research-agent") $dest
Remove-Item -Recurse -Force $tmp
Write-Host "Installed to $dest. Restart Claude Code, then type /psm-research-agent"
