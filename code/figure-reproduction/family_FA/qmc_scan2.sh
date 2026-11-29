core=$1; wait_pid=$2; shift 2; export OMP_NUM_THREADS=1 CAP=1700
while [ -n "$wait_pid" ] && kill -0 $wait_pid 2>/dev/null; do sleep 10; done
for job in "$@"; do set -- $(echo $job | tr ':' ' ')
  taskset -c $core timeout 1900 python3 bench2.py qmc $1 $2 >> qmc_scan.jsonl 2>>qmc_scan.err; done
echo d > qmc_scan2_$core.done
