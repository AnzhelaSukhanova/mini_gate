#!/bin/bash

echo "NEW|id=1|side=BUY|qty=10|px=100" | nc -q1 127.0.0.1 9999

python -m src.main &
echo "NEW|id=1|side=BUY|qty=10|px=100" | nc -q1 127.0.0.1 9999

iptables -A INPUT -p tcp --dport 9999 -j DROP
echo "NEW|id=1|side=BUY|qty=10|px=100" | nc -w 5 -q1 127.0.0.1 9999
iptables -D INPUT -p tcp --dport 9999 -j DROP

time (echo "NEW|id=1|side=BUY|qty=10|px=100" | nc -q1 127.0.0.1 9999)
tc qdisc add dev lo root netem delay 200ms
time (echo "NEW|id=1|side=BUY|qty=10|px=100" | nc -q1 127.0.0.1 9999)
tc qdisc del dev lo root
