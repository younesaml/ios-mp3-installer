#!/bin/bash
# Double-click this file to start iOS MP3 Installer.
# Keep the window open while you download. Close it (or press Ctrl+C) to stop.

cd "$(dirname "$0")" || exit 1

if curl -s -m 2 http://localhost:8790/ >/dev/null 2>&1; then
  echo "✅ iOS MP3 Installer is already running in another window."
  echo "   You can close this one."
  exit 0
fi

exec python3 server.py
