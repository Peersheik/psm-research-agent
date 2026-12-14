#!/usr/bin/env bash
# FirstSelfie PSM documentary skills installer (Mac / Linux)
# Installs psm-ideation-agent, psm-research-agent, psm-script-agent and psm-documentary
# into ~/.claude/skills. Re-run to update. Older copies go to ~/.claude/skills/_archive, never deleted.
set -e
SKILLS="psm-ideation-agent psm-research-agent psm-script-agent psm-documentary"
BASE="$HOME/.claude/skills"
ARCHIVE="$BASE/_archive/$(date +%Y%m%d-%H%M%S)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

git clone --depth 1 https://github.com/Peersheik/psm-research-agent.git "$TMP/repo"
mkdir -p "$BASE"
for s in $SKILLS; do
  [ -d "$TMP/repo/skills/$s" ] || { echo "Missing $s in the download"; exit 1; }
  if [ -d "$BASE/$s" ]; then mkdir -p "$ARCHIVE"; mv "$BASE/$s" "$ARCHIVE/$s"; fi
  cp -R "$TMP/repo/skills/$s" "$BASE/$s"
  echo "Installed $s"
done

if command -v python3 >/dev/null 2>&1; then
  python3 -c "import yt_dlp" 2>/dev/null || echo "Optional: python3 -m pip install --user yt-dlp  (YouTube view counts)"
fi
[ -d "$ARCHIVE" ] && echo "Older versions moved to $ARCHIVE"
echo "Done. Restart Claude Code, then type /psm-documentary <topic>"
