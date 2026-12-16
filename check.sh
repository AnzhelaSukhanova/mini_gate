#!/bin/bash

pytest -v

python -m src.main &
sleep 1
ss -tln
kill %1
