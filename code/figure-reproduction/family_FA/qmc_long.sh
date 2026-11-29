# long QMC runs: core, cap, then jobs A:beta
core=$1; cap=$2; shift 2; export OMP_NUM_THREADS=1 CAP=$cap
for job in "$@"; do set -- $(echo $job | tr ':' ' ')
  taskset -c $core timeout $((cap+200)) python3 bench2.py qmc $1 $2 >> qmc_long.jsonl 2>>qmc_long.err; done
echo d > qmc_long_$core.done
