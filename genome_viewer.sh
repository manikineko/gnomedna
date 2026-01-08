#!/bin/bash
cd "$(dirname "$0")"
source genome_env/bin/activate
python3 advanced_genome_viewer.py "$@"
