#!/usr/bin/env zsh
# Translate one file (called by translate.zsh). Needs OUT in the environment.

set -u
f=$1
case $f in
  _glossary/*) t="_glossary-ja/${f#_glossary/}" ;;
  _change-log/*) t="_change-log-ja/${f#_change-log/}" ;;
  *) t="ja/$f" ;;
esac
key=${f//\//__}
prompt="$OUT/$key.prompt"
{
  print "Translate the following CollectionBuilder documentation page (Jekyll Markdown) from English into Japanese."
  print "Follow the rules and the term table exactly. Do not use any tools; answer directly."
  print
  cat ja/_translation/TERMS.md
  print
  print "===== SOURCE FILE: $f ====="
  cat $f
  print "===== END OF SOURCE ====="
  print
  print "Now output the complete translated file, starting with the front matter line ---."
} > $prompt
start=$(date +%s)
if agy --model gemini-4-neon-medium --print-timeout 900s -p "$(cat $prompt)" > "$OUT/$key.raw" 2> "$OUT/$key.log"; then
  mkdir -p "${t:h}"
  python3 ja/_translation/clean.py "$OUT/$key.raw" "$t" && print "ok   $f -> $t ($(( $(date +%s) - start ))s)" || print "FAIL clean $f"
else
  print "FAIL agy $f (see $OUT/$key.log)"
fi

