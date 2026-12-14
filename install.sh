#!/usr/bin/env bash
# FirstSelfie PSM documentary skills installer (Mac / Linux)
# Installs psm-ideation-agent, psm-research-agent, psm-script-agent and psm-documentary
# into ~/.claude/skills. Works with or without git. Re-run to update.
# Older copies go to ~/.claude/skills/_archive, never deleted.
set -e
SKILLS="psm-ideation-agent psm-research-agent psm-script-agent psm-documentary"
REPO="https://github.com/Peersheik/psm-research-agent"
BASE="$HOME/.claude/skills"
ARCHIVE="$BASE/_archive/$(date +%Y%m%d-%H%M%S)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

SRC=""
if command -v git >/dev/null 2>&1 && [ -z "$PSM_FORCE_ZIP" ]; then
  git clone --depth 1 "$REPO.git" "$TMP/repo" >/dev/null 2>&1 && SRC="$TMP/repo"
fi
if [ -z "$SRC" ]; then
  echo "Downloading archive from GitHub..."
  curl -fsSL "$REPO/archive/refs/heads/main.tar.gz" | tar -xz -C "$TMP"
  SRC="$TMP/psm-research-agent-main"
fi

mkdir -p "$BASE"
for s in $SKILLS; do
  [ -d "$SRC/skills/$s" ] || { echo "Missing $s in the download"; exit 1; }
  if [ -d "$BASE/$s" ]; then mkdir -p "$ARCHIVE"; mv "$BASE/$s" "$ARCHIVE/$s"; fi
  cp -R "$SRC/skills/$s" "$BASE/$s"
  echo "Installed $s"
done

if command -v python3 >/dev/null 2>&1; then
  python3 -c "import yt_dlp" 2>/dev/null || echo "Optional: python3 -m pip install --user yt-dlp  (YouTube view counts)"
fi
if [ -d "$ARCHIVE" ]; then echo "Older versions moved to $ARCHIVE"; fi
echo "Done. Restart Claude Code, then type /psm-documentary <topic>"
