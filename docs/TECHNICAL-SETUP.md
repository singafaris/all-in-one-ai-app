# All-in-One AI App — Technical Setup (self-test first, no Play Store yet)

## Ready to test locally
- Frontend prototype: international English UI, no local-market wording.
- Backend: `backend/server.py` (Python stdlib only), binds 127.0.0.1:8787.
  - `GET /api/health`
  - `POST /api/chat` {"prompt": "..."} → real Gemini reply via the
    registered connector helper. The API key is held by the secure
    connector and never reaches browser/code/logs/repo.
  - Rate limit 20 chat requests / 10 min / IP, prompt cap 4000 chars,
    JSON only, no uploads, prompts never logged.

Run: `python3 backend/server.py`

## Security concept (before any public launch)
- Auth: OAuth (Google/Apple) or email + Argon2id password hashing + 2FA;
  httpOnly Secure SameSite session cookies; no passwords in frontend/repo.
- Per-user quotas + rate limits, abuse/spam filters, audit log.
- Approval gate before posting/sending/paying; payments only via licensed
  providers + KYC/payout rules; escrow via licensed partner, never DIY custody.
- Official platform APIs only (WhatsApp Business, Meta Graph, YouTube);
  user grants revocable permissions, data never sold or used for training.
- Secrets only in a vault/KMS; .env excluded from git.

## Not yet
- Public deployment, real login, real payments/escrow, Play Store.
  Each needs explicit approval + the security items above.
