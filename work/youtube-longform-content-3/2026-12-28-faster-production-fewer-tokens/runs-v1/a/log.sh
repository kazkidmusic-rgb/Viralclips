#!/bin/bash
# bash log.sh "what starts now"   writes the time and the machine load to out/times.tsv
cd "$(dirname "$0")"; mkdir -p out; printf '%s\t%s\t%s\n' "$(date -u +%FT%TZ)" "$(cut -d' ' -f1 /proc/loadavg)" "$1" | tee -a out/times.tsv
