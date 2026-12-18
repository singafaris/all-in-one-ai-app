# All-in-One AI App (Prototype)

End-to-end AI orchestration prototype for creators and businesses worldwide:
idea → progressive script (small → bigger → biggest) → HD vertical video →
natural voice → subtitles → 1-tap human approval → publish to
Instagram/Facebook/YouTube + reply on WhatsApp → views & payout report
(USDT / bank / e-wallet).

## Prototype features
- One-button orchestration with human approval gate
- Agent chat + cited research (simulated in frontend; real chat via backend)
- Script/video generator, voice, karaoke subtitles/.srt, meeting notes
- Social dashboard (WhatsApp shell with Instagram/Facebook tabs inside)
- Plain-language automation, no-code app builder preview
- AI marketplace (token/video/voice quota, buy/sell — simulated)
- Peer-to-peer marketplace with escrow demo + dispute/refund path
- Security panel: no password storage, revocable per-access permissions,
  data never sold or used for training, Safe & Ethical Mode, audit log

## Local backend (self-test)
`python3 backend/server.py` → http://127.0.0.1:8787
- `GET /api/health`, `POST /api/chat` (real Gemini reply via a registered
  secure connector; the API key never reaches browser/code/logs/repo)
- Rate limit 20 chat requests / 10 min / IP, prompt cap, no prompt logging
- See `docs/TECHNICAL-SETUP.md` for the security concept

## Honest status
Concept prototype with sample/simulated data. Not an official
Meta/WhatsApp/Instagram/Facebook product; commercial brand will differ.
Not connected to real accounts, wallets, or payments; no deposits or
transactions run. No claim of beating ChatGPT/Astra — that is a target,
proven only by real results. Real marketplace/escrow needs explicit
approval, KYC/payout compliance, licensed partners, and official APIs.
