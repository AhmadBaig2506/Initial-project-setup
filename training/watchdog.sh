#!/usr/bin/env bash
# Watch a training run; if progress.log stops changing for $2 seconds while
# the process (pid file) is alive, dump its Python stack (SIGUSR1 -> stack.txt)
# and exit so the caller is notified.  Usage: watchdog.sh <run_dir> [stall_s]
RUN="$1"; STALL="${2:-600}"
# Wait (up to 20 min) for the run to start and write its pid file.
for _ in $(seq 120); do [ -s "$RUN/pid" ] && break; sleep 10; done
[ -s "$RUN/pid" ] || { echo "run never started (no $RUN/pid)"; exit 1; }
touch "$RUN/progress.log"
while true; do
  PID=$(cat "$RUN/pid" 2>/dev/null)
  if [ -z "$PID" ] || ! kill -0 "$PID" 2>/dev/null; then
    echo "training process ended"; tail -3 "$RUN/progress.log"; exit 0
  fi
  AGE=$(( $(date +%s) - $(stat -c %Y "$RUN/progress.log") ))
  if [ "$AGE" -gt "$STALL" ]; then
    echo "STALL: no progress for ${AGE}s (pid $PID)"; kill -USR1 "$PID"; sleep 5
    tail -5 "$RUN/progress.log"; echo "--- stack ---"; tail -60 "$RUN/stack.txt"
    nvidia-smi --query-gpu=utilization.gpu,power.draw --format=csv,noheader
    exit 1
  fi
  sleep 60
done
