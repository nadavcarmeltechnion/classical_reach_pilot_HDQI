export OMP_NUM_THREADS=1 CAP=1000 ESS=1; F=bench4Q.jsonl
for b in 1.0 0.3; do for A in 3 4 5 6 7 8 13 18; do
  taskset -c 0 timeout 1100 python3 bench2.py qmc $A $b >> $F 2>>bench4.err || echo "{\"method\":\"qmc\",\"A\":$A,\"beta\":$b,\"t_total\":null}" >> $F
  tail -1 $F | python3 -c "import json,sys;r=json.loads(sys.stdin.read());sys.exit(0 if r.get('t_total') is not None else 1)" || break; done; done
echo Q > bench4.doneQ
