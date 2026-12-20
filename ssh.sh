#!/bin/bash

ssh -f -N -M -S /tmp/mini-gate.sock \
  -L 127.0.0.1:10000:127.0.0.1:9999 \
  $(whoami)@localhost

nc -vz -w 3 127.0.0.1 10000
echo "NEW|id=1|side=BUY|qty=10|px=100" | nc 127.0.0.1 10000

ssh -S /tmp/mini-gate.sock -O exit $(whoami)@localhost
