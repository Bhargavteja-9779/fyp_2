#!/usr/bin/env bash
# Relaunch all development runs (resumable: finished runs with DONE are skipped). One thread per process.
cd "$(dirname "$0")/.."
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p results/logs
nohup python3 run_all.py --mode full --only assoc loo scenario >> results/logs/dev_assoc.log 2>&1 &
nohup python3 run_all.py --mode full --only sens >> results/logs/dev_sens.log 2>&1 &
nohup python3 run_all.py --mode full --only devcv --pairs MRSA 3GCREC CRKP FQREC >> results/logs/dev_cv1.log 2>&1 &
nohup python3 run_all.py --mode full --only devcv --pairs 3GCRKP CRPA CRACI VREFM >> results/logs/dev_cv2.log 2>&1 &
