#!/usr/bin/env zsh
# Local build/preview for the cb-docs fork (Jekyll 3.9 via github-pages needs Ruby 3.1, so use Docker).
# Usage: zsh build.local.zsh          # build into _site
#        zsh build.local.zsh serve    # serve at http://localhost:4100/
set -euo pipefail
cd "${0:A:h}"
if [[ "${1:-}" == serve ]]; then
  docker run --rm -d --name cbdocs -v "$PWD":/srv -w /srv -v cbdocs-bundle31:/bundle -e BUNDLE_PATH=/bundle ruby:3.1 bash -c 'bundle install --quiet && bundle exec jekyll build --watch --config _config.yml,_config.dev.yml'
  # serve the built files on the host so links use http://localhost:4100 (jekyll serve inside Docker writes 0.0.0.0:4000)
  mkdir -p _site; (python3 -m http.server 4100 -d "$PWD/_site" >/dev/null 2>&1 &)
  echo "serving: http://localhost:4100/  (stop: docker stop cbdocs)"
else
  docker run --rm -v "$PWD":/srv -w /srv -v cbdocs-bundle31:/bundle -e BUNDLE_PATH=/bundle ruby:3.1 bash -c 'bundle install --quiet >/dev/null && bundle exec jekyll build 2>&1 | grep -v "does not call super"'
fi
