# Stage302: REMEDA Proxy API

## Overview

Stage302 introduces a proxy API layer that connects the REMEDA UI to the external Stage289 Verification API.

This stage transforms REMEDA from a UI-based prototype into a working SaaS architecture.

## Architecture

Stage301 UI  
↓  
Stage302 Proxy API  
↓  
Stage289 Verification API  
↓  
accept / pending / reject  

## Key Concept

- UI = Display
- API = Trust
- Proxy = Enable

Stage302 solves the browser CORS limitation by introducing a server-side proxy.

## What This Stage Proves

- External verification API can be used reliably
- Browser CORS limitations can be bypassed safely
- Verification results can be reproduced through an API layer
- REMEDA can function as a real service

## Example Output


decision: accept
trust_score: 1
url_fetch_ok: true
manifest_present: true


## Important Note

Signature errors may appear if the upstream API does not have a GPG private key configured.
This does not affect verification results.

## Live Service

(Replace with your Render URL)
https://stage302.onrender.com

## Next Stage

- API authentication (API keys)
- Logging & persistence (SQLite)
- Signed verification receipts (YubiKey / GPG)

## License

MIT License

Copyright (c) 2025 Motohiro Suzuki
