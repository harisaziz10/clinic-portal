# clinic-portal — an intentionally vulnerable sample app

> **Do not deploy this code.** It is a test target for AEGIS, a deadline-driven security
> scanner. Every risk below was planted on purpose and every credential is **fake**.

A small patient-records portal: a Django API (`api/`) and a JavaScript frontend (`web/`).
Its last commit is deliberately old, so it also looks abandoned.

## What's planted

| Category | Where | Detail |
|---|---|---|
| Vulnerable dependency — **used** | `api/records/` | `Django==2.2.0`, `Pillow==8.0.0` (decodes uploaded photos), `cryptography==3.2` |
| Vulnerable dependency — **used** | `web/src/notes.js` | `marked@0.3.6` (renders notes to HTML), `moment@2.19.3` |
| Vulnerable dependency — **imported, never called** | `api/records/templates.py`, `web/src/notes.js` | `Jinja2==2.10`, `ws@7.4.0` |
| Vulnerable dependency — **declared only** | manifests | `urllib3==1.24.1`, `node-fetch@2.6.0` |
| Copyleft license (**AGPL**) | `api/requirements.txt` | `PyMuPDF` |
| Secrets in current code | `api/records/settings.py`, `deploy/server.key` | database password, RSA private key |
| Secrets **only in git history** | `deploy/credentials.json` (added, then deleted) | Slack bot token, Anthropic API key |
| End-of-life runtimes | `Dockerfile`, `web/.nvmrc` | Python 3.8, Node.js 18 |
| Retired AI models | `api/records/summarize.py` | `gpt-4.5-preview`, `text-davinci-003`, `claude-3-5-sonnet-20241022` |
| Abandoned repository | git history | no commits for well over 180 days |
| TLS certificates to track | `.env.example` | real public hosts |

## The git history is part of the test

```
* Add PDF visit reports                 <- latest commit, backdated (inactive repo)
* Remove credentials from repo          <- credentials.json deleted
* Initial commit                        <- credentials.json with tokens committed
```

Keep all three commits when you push.

## Scanning it with AEGIS

Push this repository to GitHub (public), open the AEGIS dashboard, paste
`https://github.com/<you>/clinic-portal` and click **Scan**.
