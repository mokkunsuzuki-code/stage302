# Stage302: REMEDA Proxy API

## Overview

Stage302 introduces a proxy API layer between the REMEDA UI and the external Stage289 Verification API.

## Architecture

```text
Stage301 UI
↓
Stage302 Proxy API
↓
Stage289 Verification API
↓
accept / pending / reject
Why Stage302 Matters

Stage301 proved that browser-based direct API access can be blocked by CORS.

Stage302 solves this by introducing a server-side proxy layer.

Core Value
Avoids browser CORS limitations
Enables SaaS-style API architecture
Keeps Stage289 as the external verification engine
Converts REMEDA from UI demo into a working service structure
Local Run
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py

Open:

http://127.0.0.1:3020
Health Check
http://127.0.0.1:3020/api/health
License

MIT License

Copyright (c) 2025 Motohiro Suzuki
