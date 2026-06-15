# FocusFlow Marketing Agent Suite

**Business:** FocusFlow — Etsy digital products (planners, trackers, templates)
**Repo:** https://github.com/browell717-cyber/focusflow-marketing (private)
**Owner:** Ben Rowell | ben@benfranklinplumbingnwa.com
**Built by:** VOLT (RevenueAI Operator v2.4)

## Shared Knowledge Base
Read `~/claude-docs/CLAUDE.md` at session start. Check architecture/ and plans/ before building anything.

---

## Agent Registry

| Agent | Folder | Status | Trigger |
|---|---|---|---|
| SCOUT | `agents/scout/` | ✅ Built | Monday 6 AM CT |
| PULSE | `agents/pulse/` | ✅ Built | Daily 7 AM CT |
| CREATOR | `agents/creator/` | 🔜 Week 2 | New product or Wednesday |
| LAUNCHPAD | `agents/launchpad/` | 🔜 Week 3 | Ben approves content batch |

## Project Structure

```
focusflow-marketing/
  agents/
    scout/          # SCOUT — market research agent
    pulse/          # PULSE — analytics + daily digest
    creator/        # CREATOR — Canva content generation
    launchpad/      # LAUNCHPAD — Meta + Pinterest distribution
  shared/           # Shared utils, logger, config loader
  scripts/          # setup.sh, test_all.sh, run_all.sh
  docs/             # architecture/, plans/, backlog/
  .env.example      # All credentials template
  requirements.txt  # All Python deps
  SETUP-GUIDE.md    # Full setup instructions for non-technical user
```

## Required Environment Variables

All credentials live in `.env` — never committed to git.
See `.env.example` for the full list and `SETUP-GUIDE.md` for how to get each one.

```
ETSY_API_KEY
ETSY_SHOP_ID
META_ACCESS_TOKEN
META_AD_ACCOUNT_ID
META_APP_ID
META_APP_SECRET
CANVA_API_TOKEN
PINTEREST_ACCESS_TOKEN
SERPAPI_KEY
OUTLOOK_CLIENT_ID
OUTLOOK_CLIENT_SECRET
OUTLOOK_TENANT_ID
NOTIFICATION_EMAIL=ben@benfranklinplumbingnwa.com
```

## Dry-Run Rule

Every agent has `--dry-run` flag. Always test with `--dry-run` first.
Never run live without Ben's explicit "go live" confirmation.

## Session Start Protocol

1. Read `docs/plans/plan-focusflow-marketing.md` — pick up at first unchecked step
2. Check `docs/architecture/` — follow existing patterns
3. Always `--dry-run` before live execution
