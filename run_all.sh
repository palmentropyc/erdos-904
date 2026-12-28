#!/bin/sh
# Runs all checks (Python 3 without packages and a C compiler, about half a minute). The theorems are proved by hand in PROOF.md.
# If the program geng of nauty is found, the runs of logs/geng.log are repeated too (about a minute more).
cd "$(dirname "$0")" || exit 1
mkdir -p logs bin
CC=${CC:-cc}
$CC -O2 -Wall -o bin/extremal code/extremal.c -lm || exit 1
run() { # run LOG COMMAND...: the command must succeed
  log=logs/$1.log; shift
  "$@" >> "$log" 2>&1 || { cat "$log"; echo "FAILED $*"; exit 1; }
}
reject() { # reject LOG COMMAND...: control, the command must end with exit code 1
  log=logs/$1.log; shift
  "$@" >> "$log" 2>&1
  [ $? -eq 1 ] || { cat "$log"; echo "FAILED control accepted: $*"; exit 1; }
  echo "control rejected as expected: $*" >> "$log"
}
rm -f logs/extremal.log logs/constructions.log
for n in 2 3 4 5 6 7 8; do run extremal bin/extremal $n; done
reject extremal bin/extremal 8 2
reject extremal bin/extremal 6 3
reject extremal bin/extremal 7 4
run constructions python3 -O -B code/constructions.py
cat logs/extremal.log logs/constructions.log
G=$(command -v geng || command -v nauty-geng)
if [ -n "$G" ]; then
  rm -f logs/geng.log
  for range in 4 5 6 7 8 "9 0:16" "10 0:20" "11 0:17" "12 0:15" "13 0:14" "11 14:14"; do
    echo "geng -q $range | extremal -" >> logs/geng.log
    # shellcheck disable=SC2086
    "$G" -q $range > bin/graphs || exit 1
    bin/extremal - < bin/graphs >> logs/geng.log || { cat logs/geng.log; echo FAILED; exit 1; }
  done
  bin/extremal - 1 < bin/graphs >> logs/geng.log
  [ $? -eq 1 ] || { cat logs/geng.log; echo "FAILED control accepted: type (O3) with six vertices"; exit 1; }
  echo "control rejected as expected: type (O3) with six vertices" >> logs/geng.log
  "$G" -q 8 > bin/graphs || exit 1
  bin/extremal - 5 < bin/graphs >> logs/geng.log
  [ $? -eq 1 ] || { cat logs/geng.log; echo "FAILED control accepted: Corollary with n <= 2r+2"; exit 1; }
  echo "control rejected as expected: Corollary with n <= 2r+2" >> logs/geng.log
  cat logs/geng.log
else
  echo "geng not found: the runs of logs/geng.log were not repeated"
fi
rm -rf bin
echo ALL OK
