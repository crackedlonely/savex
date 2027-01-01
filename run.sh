#!/bin/bash
cd "$(dirname "$0")"
if [ ! -f .env ]; then
  cp .env.example .env
  echo "Created .env - fill in your API_ID and API_HASH, then run again."
  exit 0
fi
pip install -r requirements.txt
python3 savex.py
