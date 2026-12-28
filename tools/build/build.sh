#!/bin/sh
# בונה את כל דפי האתר מחדש. הרצה: sh tools/build/build.sh
set -e
D=$(cd "$(dirname "$0")" && pwd)
for s in themes topage unify pages en post; do python3 -I "$D/$s.py" >/dev/null; done
echo built
