#!/usr/bin/env bash
# Build in a new temporary directory. Archived measurements are kept intact.
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
if [[ -f SHA256SUMS ]]; then sha256sum -c --quiet SHA256SUMS; fi
d=$(mktemp -d)
echo "Temporary outputs: $d"
export OMP_NUM_THREADS=3 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for app in matcher replay parity weights online policy audit/graph_audit; do
    g++ -O3 -march=native -std=c++17 "$app.cpp" -lz -o "$d/${app##*/}"
done
python3 tests.py "$d/matcher"
"$d/matcher" data/Edges.gz extract "$d"
gzip -dc results/Witnesses.gz | cmp - "$d/cycles.bin"
"$d/parity" data/Edges.gz data/Parity.gz "$d/cycles.bin" > "$d/parity.csv"
"$d/weights" "$d/events.bin" "$d/mass.bin"
"$d/online" "$d/mass.bin" "$d/cycles.bin" > "$d/online.csv"
"$d/policy" "$d/mass.bin" "$d/cycles.bin" > "$d/policy.csv"
(cd "$d"; ./graph_audit "$here/data/Edges.gz" > summary.txt; python3 "$here/forecast.py" "$here/data" > forecasts.txt)
python3 cache.py "$d" "$d"
python3 weighted.py "$d" "$d" "${@}"
for name in parity.csv online.csv summary.txt multiplicities.csv support.csv delays.csv losses.csv; do
    cmp "results/$name" "$d/$name"
done
python3 compare.py "$d"
"$d/matcher" data/Edges.gz bench 13 > "$d/timing.csv"
"$d/replay" data/Edges.gz 9 > "$d/replay.csv"
python3 summary.py "$d"
echo "All checks passed. Original results are unchanged. Fresh results are in $d"
