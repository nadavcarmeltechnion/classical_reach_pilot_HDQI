# QMC at A = 8, 13, beta J = 0.3 (ESS criterion, cap 1000 s) -> rerun_q.jsonl; exact pilot, all A -> rerun_e.jsonl
q() { export OMP_NUM_THREADS=1 CAP=1000 ESS=1
      for A in 8 13; do taskset -c 0 timeout 1100 python3 bench2.py qmc $A 0.3 >> rerun_q.jsonl 2>>rerun.err || echo "{\"method\":\"qmc\",\"A\":$A,\"beta\":0.3,\"t_total\":null}" >> rerun_q.jsonl; done; echo q > rerun_q.done; }
e() { export OMP_NUM_THREADS=1
      for b in 0.3 1.0; do for A in 3 5 8 13 18 23 28 33; do taskset -c 1 timeout 1100 python3 bench2.py exact $A $b >> rerun_e.jsonl 2>>rerun.err; done; done; echo e > rerun_e.done; }
q & e & wait
