#!/bin/sh
# This is a little script to apply the diffs in a patch directory to the corresponding file
# in your local working tree. The idea is to keep only the diffs in the patch directories under
# version control and then apply this script to the diffs to create the actual source code files
# which are then compiled the usual way. This makes the maintainance of RAMSES patches easier when
# the corresponding source code files change. However, it keeps alive the RAMSES patching strategy
# where various patches can be combined, etc.

# Andreas

# USAGE : sh apply_diffs.sh path/to/patch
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

wdir=$(pwd)
case "$PATCHDIR" in
    /*) patch_abs=$PATCHDIR ;;
    *)  patch_abs=$wdir/$PATCHDIR ;;
esac

cd "$tmp_dir"

find "$patch_abs" -name "*.f90_diff" -printf "%f\n" | while IFS= read -r file
do
    echo "$patch_abs/$file"
    base=$(printf '%s\n' "$file" | sed -e 's/_diff$//')
    patch "$base" < "$patch_abs/$file"
    cp "$base" "$patch_abs/"
done

for rej in *.rej; do
    if [ -e "$rej" ]; then
        cp "$rej" "$patch_abs/"
    fi
done
cd "$wdir"
