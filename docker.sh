#!/bin/bash

docker rm -f lab 2>/dev/null || true
docker build -t mini-gate .
#docker run --rm mini-gate
docker run -d --name lab --cap-add=NET_ADMIN -p 127.0.0.1:9999:9999 mini-gate sleep infinity
docker exec -it lab bash