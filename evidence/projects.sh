#!/bin/sh
# Read ten public documents, without cookies, authentication, JS or form posts.
set -eu
cd "$(dirname "$0")/.."
dest=$(mktemp -d)
printf 'Files: %s\n' "$dest"
date -u '+%Y-%m-%dT%H:%M:%SZ'
get() {
  printf '%s\n' "$2"
  code=$(curl -q -fsS --max-time 25 -o "$dest/$1.html" -w '%{http_code}' "$2") || exit 2
  if [ "$code" != 200 ]; then printf 'HTTP %s\n' "$code" >&2; exit 2; fi
}
get sp-map https://spz4.ru/sitemap.xml
get analog https://spz4.ru/analog
get sp-6204 https://spz4.ru/analog/6204
get sp-60204 https://spz4.ru/katalog/sharikovye-radialnye/60204
catalog=https://xn--d1aibgijcmik.xn--p1ai/proekty/
get sd-proj "$catalog"
for house in madina tim markus; do get "sd-$house" "$catalog$house/"; done
get lw-pvc https://pokraska-okon-luxwindow.ru/pokraska-plastikovyh-okon
get lw-al https://pokraska-okon-luxwindow.ru/pokraska-alyuminievyh-okon
python3 evidence/projects.py "$dest"
