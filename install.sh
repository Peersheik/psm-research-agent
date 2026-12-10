#!/usr/bin/env bash
# Installs /psm-research-agent as a global Claude Code skill (Mac/Linux)
set -e
dest="$HOME/.claude/skills/psm-research-agent"
tmp="$(mktemp -d)"
git clone --depth 1 https://github.com/Peersheik/psm-research-agent.git "$tmp"
rm -rf "$dest"; mkdir -p "$HOME/.claude/skills"
cp -R "$tmp/skills/psm-research-agent" "$dest"
rm -rf "$tmp"
echo "Installed to $dest. Restart Claude Code, then type /psm-research-agent"
