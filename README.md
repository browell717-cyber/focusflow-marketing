# focusflow-marketing

FocusFlow marketing automation agent suite.
Built by VOLT for Ben Rowell | Private repo — browell717-cyber

## Agents

| Agent | Status | Trigger | Purpose |
|---|---|---|---|
| **SCOUT** | ✅ Built | Monday 6 AM CT | Market research: Etsy + Pinterest + Google Trends |
| **PULSE** | ✅ Built | Daily 7 AM CT | Analytics digest: Etsy stats + Meta Ads metrics |
| **CREATOR** | 🔜 Week 2 | New product / Wednesday | Auto-generate Canva social content |
| **LAUNCHPAD** | 🔜 Week 3 | Ben approves content | Publish to Instagram, Facebook, Pinterest |

## Quick Start

```bash
# 1. Copy credentials template
cp .env.example .env
# Fill in .env — see SETUP-GUIDE.md for step-by-step instructions

# 2. Install dependencies
pip3 install -r requirements.txt

# 3. Test everything (dry run — no live calls)
bash scripts/dry_run_all.sh

# 4. Schedule agents (see SETUP-GUIDE.md Step 10)
```

## Full Setup

See **SETUP-GUIDE.md** — step-by-step instructions for all API credentials.

## Credentials Needed

| Credential | Where to get it |
|---|---|
| `ETSY_API_KEY` | etsy.com/developers |
| `META_ACCESS_TOKEN` | developers.facebook.com |
| `META_AD_ACCOUNT_ID` | Meta Business Suite → Ad Accounts |
| `CANVA_ACCESS_TOKEN` | canva.com/developers |
| `PINTEREST_ACCESS_TOKEN` | developers.pinterest.com |
| `SERPAPI_KEY` | serpapi.com (free) |

All credentials go in `.env` — never committed to GitHub.

## Structure

```
focusflow-marketing/
  agents/scout/     # SCOUT — market research
  agents/pulse/     # PULSE — analytics
  agents/creator/   # CREATOR (Week 2)
  agents/launchpad/ # LAUNCHPAD (Week 3)
  shared/           # Config, logger, notifications
  scripts/          # dry_run_all.sh
  docs/             # architecture, plans, backlog
  .env.example      # Credential template
  SETUP-GUIDE.md    # Full setup instructions
```
