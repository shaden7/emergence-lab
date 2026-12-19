#!/usr/bin/env bash
# Provenance copy (2026-12-19 live run). Runs JorenB/3d-cdt 5720c0b (unmodified) in chunks of 20 thermal sweeps;
# expects ../../src/3dcdt.x relative to run/N<N>/ and run/init-T96.cdt from 3dcdt_gen_init.py 0 96.
# usage: drive.sh N WALLSEC   (volfixswitch 1: target total N3; 1 sweep = N attempts; 20 sweeps per chunk)
set -u
N=$1; WALL=$2; D=$PWD/run/N$N; mkdir -p $D/geoms $D/out; cd $D
BIN=$PWD/../../src/3dcdt.x
cp ../init-T96.cdt cur.cdt
K3=1.703; c=0; t0=$(date +%s)
while (( $(date +%s) - t0 < WALL )); do
  c=$((c+1))
  cat > cfg.dat <<C
k0 5.0
k3 $K3
genus 0
targetvolume $N
target2volume 0
volfixswitch 1
seed $((1000+c))
outputdir out
fileid N$N
thermalsweeps 20
measuresweeps 0
ksteps $((N/1000))
strictness 3
v1 1
v2 1
v3 1
infile cur.cdt
outfile next.cdt
C
  s=$(date +%s.%N)
  if ! timeout 900 $BIN cfg.dat > chunk.log 2>&1; then echo "chunk $c FAILED/TIMEOUT" >> drive.log; break; fi
  e=$(date +%s.%N)
  grep '^Thermal:' chunk.log | awk -v c=$c '{print c, $0}' >> sweeps.log
  K3=$(grep '^Thermal:' chunk.log | tail -1 | sed 's/.*k3: //' | tr -d ' ')
  # the last export is after sweep 20 (i%2==0); k3 after final tune is not printed, use last printed
  mv next.cdt cur.cdt; cp cur.cdt geoms/c$(printf %05d $c).cdt
  echo "$c $(echo "$e - $s" | bc) k3=$K3" >> drive.log
done
echo DONE >> drive.log
