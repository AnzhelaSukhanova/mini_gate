#!/bin/bash

docker build -t mini-gate .
docker run --rm mini-gate