@echo off
cd /d %~dp0
if not exist .env (
  copy .env.example .env
  echo Created .env - fill in your API_ID and API_HASH, then run again.
  pause
  exit
)
pip install -r requirements.txt
python savex.py
pause
