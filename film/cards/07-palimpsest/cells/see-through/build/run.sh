#!/bin/sh
# rerun everything for cell see-through
cd "$(dirname "$0")" && python3 make_ledger.py && python3 run.py && python3 sound_encode.py && python3 layers_export.py && python3 proofs.py
