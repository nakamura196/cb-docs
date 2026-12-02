#!/usr/bin/env zsh
# Translate cb-docs pages into Japanese with agy (Gemini 4 Neon), several files in parallel.
#
# Usage (from the repository root):
#   zsh ja/_translation/translate.zsh [-j 8] [--force] [file ...]
#   no files given = every source page (index.md, docs/**/*.md, _glossary/*.md, _change-log/*.md)
#
# Each source is sent in the prompt itself (agy does not read local files), with TERMS.md.
# The answer is written to the target path:
#   index.md            -> ja/index.md
#   docs/x/y.md         -> ja/docs/x/y.md
#   _glossary/x.md      -> _glossary-ja/x.md
#   _change-log/x.md    -> _change-log-ja/x.md
# Existing targets are skipped unless --force. Raw answers and logs go to ja/_translation/out/.
# After this, run: python3 ja/_translation/postprocess.py
set -euo pipefail
cd "${0:A:h}/../.."

jobs=8; force=0; files=()
while (( $# )); do
  case $1 in
    -j) jobs=$2; shift 2 ;;
    --force) force=1; shift ;;
    *) files+=$1; shift ;;
  esac
done
if (( ${#files} == 0 )); then
  files=(index.md docs/**/*.md(N) _glossary/*.md(N) _change-log/*.md(N))
fi

target_of() {
  case $1 in
    _glossary/*) print "_glossary-ja/${1#_glossary/}" ;;
    _change-log/*) print "_change-log-ja/${1#_change-log/}" ;;
    *) print "ja/$1" ;;
  esac
}

out=ja/_translation/out; mkdir -p $out
todo=()
for f in $files; do
  t=$(target_of $f)
  if (( force == 0 )) && [[ -s $t ]] && ! grep -q '試験用のページ' $t; then continue; fi
  todo+=$f
done
print "to translate: ${#todo} files, $jobs in parallel"
(( ${#todo} == 0 )) && exit 0

export OUT=$out
print -l -- $todo | xargs -n 1 -P $jobs zsh ja/_translation/one.zsh
