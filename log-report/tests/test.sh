#!/bin/bash
# pytest and pytest-json-ctrf are baked into environment/Dockerfile,
# so nothing is installed here at verify time.
set -uo pipefail

mkdir -p /logs/verifier

# Run the tests and emit the CTRF report Harbor expects.
pytest /tests/test_outputs.py -rA --ctrf /logs/verifier/ctrf.json
status=$?

# Write the reward Harbor reads: 1 if all tests passed, 0 otherwise.
if [ $status -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
