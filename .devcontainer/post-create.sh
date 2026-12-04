#!/usr/bin/env bash
set -euo pipefail
# ffmpeg for video/audio recipes; Chromium deps come with the social-video-posts engine setup.
sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg >/dev/null
pip install --quiet --upgrade pip
pip install --quiet -r requirements.txt
[ -f .env ] || cp .env.example .env
(cd web && npm ci --silent)
echo "✅ Ready. Preview the site with: cd web && npm run dev"
