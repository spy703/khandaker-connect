# Khandaker Connect Automation

A staged, policy-compliant automation backend for Khandaker Connect Service Hub.

## Current stage
This branch establishes a safe backend foundation only. It does not publish posts, send messages, or modify the Facebook Page yet.

## Planned modules
1. Content drafting and approval queue
2. Meta Graph API publishing for authorized Page assets
3. Scheduled publishing
4. Messenger webhook and approved FAQ replies
5. Comment inbox triage and human handoff
6. Customer lead records and consent-aware follow-up
7. Analytics and weekly reports

## Safety rules
- Use official Meta APIs and permissions only.
- Never collect Facebook passwords, session cookies, or browser tokens.
- Keep secrets in local environment variables; never commit `.env`.
- Require human approval before public posts or outbound customer messages in the initial release.
- Respect Meta rate limits, messaging windows, user consent, and platform policies.
- Store the minimum customer data needed and protect it.

## Run on Kali / Termux
Use Python 3.11+ (Python 3.14 may work, but verify package wheels first).

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r automation/requirements.txt
cp automation/.env.example automation/.env
uvicorn automation.app.main:app --host 127.0.0.1 --port 8000
```

Health check: `http://127.0.0.1:8000/health`

Do not expose the development server publicly. Production deployment and HTTPS webhook setup are a later stage.
