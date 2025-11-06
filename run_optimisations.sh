#!/bin/bash
for opt in O0 O1 O2 O3; do
    echo "Running $opt..."
    ./cmake-build-debug/$opt > results_$opt.txt
done
