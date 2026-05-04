# REMEDA Stage319 — API Key + AI Vulnerability Proof Input

Stage319 turns Stage318 from a sales-ready landing page into a usable product prototype.

## What Stage319 adds

- API key auto issuance
- AI vulnerability result input form
- API-key protected verification
- Proof JSON generation
- Proof URL output

## Flow

AI vulnerability result  
→ API key  
→ Verification  
→ Proof URL

## Run locally

```bash
cd ~/Desktop/test/stage319
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py

Open:

http://127.0.0.1:3190

Health check:

curl http://127.0.0.1:3190/api/health
Stage

319

License

MIT License (c) 2025 Motohiro Suzuki
