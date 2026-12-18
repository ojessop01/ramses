#!/bin/sh
# This is a little script to build the diffs for all files in a given patch directory. The
# diffs should be put under version control rather than the actual source code files. This
# makes the maintainance of RAMSES patches easier when the corresponding source code files
# change. However, it keeps alive the RAMSES patching strategy where various patches can be
# combined, etc.

# Andreas

# USAGE : sh build_diffs.sh path/to/patch
# Should be run from ramses directory (the one that contains /bin /amr etc)

set -eu

if [ $# -lt 1 ]; then
    echo "Usage: $0 path/to/patch" >&2
    exit 1
fi

PATCHDIR=$1
SOLVER=hydro
tmp_dir=$(mktemp -d)
trap 'rm -rf "$tmp_dir"' EXIT

cp "$SOLVER"/*.f90 "$tmp_dir"
cp aton/*.f90 "$tmp_dir"
cp hydro/*.f90 "$tmp_dir"
cp pm/*.f90 "$tmp_dir"
cp poisson/*.f90 "$tmp_dir"
cp amr/*.f90 "$tmp_dir"
cp rt/*.f90 "$tmp_dir"

find "$PATCHDIR" -name "*.f90" -printf "%f\n" | while IFS= read -r file
do
    echo "$file"
    diff -u "$tmp_dir/$file" "$PATCHDIR/$file" > "$PATCHDIR/${file}_diff" || true
done
