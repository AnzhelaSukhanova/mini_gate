#!/bin/bash

pytest -v

python -m src.main &
sleep 1
echo
ps aux | grep main
echo
ss -tln
echo
ping -c 3 127.0.0.1
echo
mtr -rw 127.0.0.1
