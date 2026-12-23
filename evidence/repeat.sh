#!/bin/sh
# Five public GET requests. No cookies, credentials, scripts or form submissions.
set -eu
cd "$(dirname "$0")/.."
dest=$(mktemp -d)
printf 'Files: %s\n' "$dest"
date -u '+%Y-%m-%dT%H:%M:%SZ'
result=0
for slug in dogovor-na-razrabotku-sajta geo indeks-citiruemosti prava-na-sajt-posle-razrabotki tz-na-sajt
do
  url="https://eco-os.ru/standarty/$slug"
  if ! status=$(curl -q -sS --max-time 25 -D "$dest/$slug.headers" -o "$dest/$slug.html" -w '%{http_code}' "$url"); then
    printf 'Request failed: %s\n' "$url" >&2
    result=2
    continue
  fi
  printf '%s %s\n' "$status" "$url"
  if [ "$status" != 200 ]; then
    result=2
    continue
  fi
  python3 tools/check.py "$dest/$slug.html" "$url" || {
    code=$?
    printf 'Check exit code %s\n' "$code" >&2
    if [ "$code" -gt "$result" ]; then result=$code; fi
  }
done
exit "$result"
