#!/bin/sh
set -e
nice -n 10 python3 compute.py 600 results.csv
nice -n 10 python3 verify.py
nice -n 10 python3 alt_verify.py
