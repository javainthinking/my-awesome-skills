#!/bin/sh
# Generate one presenter image with codex's built-in image tool, keeping the
# identity of the reference photo(s).
# usage: gen_portrait.sh <project_dir> <name> "<scene prompt>" <ref1.jpg> [ref2.jpg ...]
# writes <project_dir>/gen/<name>.png ; log in <project_dir>/logs/<name>.log
set -e
P=$(cd "$1" && pwd); NAME=$2; PROMPT=$3; shift 3
[ $# -ge 1 ] || { echo "need at least one reference photo" >&2; exit 2; }
mkdir -p "$P/gen" "$P/logs"
IMGS=""; i=0
for r in "$@"; do
  ext=${r##*.}; case "$ext" in [Hh][Ee][Ii][Cc]|[Hh][Ee][Ii][Ff]) sips -s format jpeg "$r" --out "$P/gen/ref$i.jpg" >/dev/null; f="ref$i.jpg";; *) f="ref$i.$ext"; cp "$r" "$P/gen/$f";; esac
  IMGS="$IMGS -i $f"; i=$((i+1))
done
cd "$P/gen"
# shellcheck disable=SC2086
codex exec --skip-git-repo-check -s workspace-write -C "$P/gen" $IMGS -o "../logs/$NAME.last.txt" -- "$PROMPT

Use your image generation tool with the attached reference photo(s) as the identity reference. Keep the person's identity faithful: same face shape, eyes, eyebrows, hairstyle, skin tone, and glasses if they wear any; natural, calm expression unless asked otherwise. Photorealistic, high-end editorial photography quality, natural skin texture, no text, no letters, no logos, no watermarks in the image. Output a vertical 2:3 portrait-orientation image (e.g. 1024x1536). Save the final image as a PNG file named $NAME.png in the current working directory ($P/gen). If the generated image lands elsewhere, copy it to that exact path. Reply with the saved path only." > "../logs/$NAME.log" 2>&1
test -s "$P/gen/$NAME.png" && echo "$P/gen/$NAME.png" || { echo "FAILED: see $P/logs/$NAME.log" >&2; exit 1; }
