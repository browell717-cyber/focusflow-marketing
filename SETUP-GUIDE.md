# FocusFlow Marketing Suite — Setup Guide

**For:** Ben Rowell
**Built by:** VOLT
**Time to complete:** ~45 minutes total

---

## Overview

You need to set up 5 things before the agents can run:
1. Meta Business Suite (Facebook/Instagram) — for FocusFlow
2. Etsy API key
3. Canva API access
4. Pinterest developer app
5. SerpAPI key (Google Trends)

Then you'll drop all the credentials into a `.env` file and run a test.

---

## Step 1 — Create Meta Business Suite for FocusFlow

Meta Business Suite is a free Facebook tool that lets you manage ads for a business.
You currently have one for Ben Franklin Plumbing — you need a SEPARATE one for FocusFlow.

### 1A — Create a Facebook Page for FocusFlow

1. Go to **facebook.com** and log in with your personal account
2. Click the **≡ Menu** (top right) → **Pages**
3. Click **Create new Page**
4. Fill in:
   - **Page Name:** FocusFlow Planners (or similar)
   - **Category:** Digital creator OR Shopping & retail
   - **Description:** Digital planners, trackers & templates for focused living
5. Click **Create Page**
6. Upload a profile photo and cover image (use your Canva designs)
7. **Save the Page ID** — you'll need it later
   - Go to your page → About → Page Transparency → Page ID

### 1B — Create a Meta Business Account for FocusFlow

> ⚠️ Use a DIFFERENT email than your Ben Franklin Plumbing business account, OR create it as a second business under the same account. Do NOT mix the two businesses.

1. Go to **business.facebook.com**
2. Click **Create Account** (top right)
3. Fill in:
   - **Business name:** FocusFlow LLC (or your entity name)
   - **Your name:** Ben Rowell
   - **Business email:** (use ben@benfranklinplumbingnwa.com or a dedicated FocusFlow email)
4. Click **Submit** → verify your email
5. You're now in Meta Business Suite for FocusFlow

### 1C — Connect Your FocusFlow Facebook Page

1. In Business Suite → **Accounts → Pages**
2. Click **Add → Add a Page**
3. Select your FocusFlow page
4. Click **Add Page**

### 1D — Create a Meta Ad Account for FocusFlow

1. In Business Suite → **Accounts → Ad Accounts**
2. Click **Add → Create a new ad account**
3. Fill in:
   - **Ad account name:** FocusFlow Ads
   - **Currency:** USD
   - **Time zone:** America/Chicago
4. Click **Create**
5. **Add a payment method** — credit card (required even for $0 spend right now)
6. **Save your Ad Account ID** — it looks like `act_1234567890`
   - In Business Suite → Ad Accounts → your new account → Account ID

### 1E — Connect Instagram for FocusFlow

1. First, create an **Instagram Business account** for FocusFlow:
   - Open Instagram app → Settings → Account → Switch to Professional Account
   - Choose **Creator** or **Business**
   - Link it to your FocusFlow Facebook page
2. Back in Meta Business Suite → **Accounts → Instagram accounts**
3. Click **Add → Connect your Instagram account**
4. Log in with your FocusFlow Instagram credentials
5. **Save your Instagram Account ID** — you'll find it under:
   - Business Suite → Instagram account → Account ID

### 1F — Get Your Meta Access Token

1. Go to **developers.facebook.com**
2. Click **My Apps → Create App**
3. Choose **Business** type → Next
4. Fill in:
   - **App name:** FocusFlow Marketing
   - **App contact email:** your email
   - **Business account:** FocusFlow (the one you just created)
5. Click **Create App**
6. In your new app → **Add Products → Marketing API** → Set Up
7. Go to **Tools → Graph API Explorer**
8. Select your FocusFlow app from the dropdown
9. Click **Generate Access Token**
10. Select permissions:
    - `ads_management`
    - `ads_read`
    - `pages_manage_posts`
    - `instagram_basic`
    - `instagram_content_publish`
    - `business_management`
11. Click **Generate Token** → copy it
12. **Convert to Long-Lived Token** (tokens expire in 60 days; long-lived = 60 days renewable):
    - In Graph API Explorer, call:
      ```
      GET /oauth/access_token?
        grant_type=fb_exchange_token&
        client_id={YOUR_APP_ID}&
        client_secret={YOUR_APP_SECRET}&
        fb_exchange_token={SHORT_TOKEN}
      ```
    - Copy the new `access_token` from the response
13. **Save:**
    - App ID (from your app's dashboard → App Settings → Basic)
    - App Secret (same place → show)
    - Long-lived Access Token

---

## Step 2 — Get Your Etsy API Key

1. Go to **etsy.com/developers**
2. Click **Register as a developer** (if first time) → verify your account
3. Click **Create a new app**
4. Fill in:
   - **App name:** FocusFlow Research Agent
   - **App description:** Internal analytics and research tool
   - **What will you use the API for?** Analytics and research
   - **Do you plan to use OAuth?** No (for basic read-only access)
5. Click **Read & Agree** → **Register Application**
6. You'll see your **Keystring** — this is your `ETSY_API_KEY`
7. **Get your Shop ID:**
   - Go to your Etsy shop page
   - The URL is `etsy.com/shop/YourShopName`
   - Make a test API call to get the numeric ID:
     ```
     https://openapi.etsy.com/v3/application/shops/YourShopName
     Header: x-api-key: YOUR_KEY
     ```
   - The response includes `"shop_id": 12345678` — save that number

---

## Step 3 — Get Canva API Access

The Canva API allows CREATOR agent to generate and export designs automatically.

1. Go to **canva.com/developers**
2. Sign in with your Canva account
3. Click **Create an integration**
4. Fill in:
   - **Integration name:** FocusFlow Creator Agent
   - **Description:** Automated content generation for FocusFlow marketing
   - **Integration type:** Private integration (not for public use)
5. Click **Create**
6. In your integration settings:
   - Copy the **Client ID** → `CANVA_CLIENT_ID`
   - Copy the **Client Secret** → `CANVA_CLIENT_SECRET`
7. **Get an access token:**
   - The Canva API uses OAuth 2.0. For a private integration, use:
     ```
     POST https://api.canva.com/rest/v1/oauth/token
     Body:
       grant_type=client_credentials
       client_id=YOUR_CLIENT_ID
       client_secret=YOUR_CLIENT_SECRET
     ```
   - Copy the returned `access_token` → `CANVA_ACCESS_TOKEN`

> 💡 **Note:** Canva API is still in limited access for some features. If content publishing isn't available yet, CREATOR will fall back to generating designs in Canva and exporting them for manual review. This doesn't block SCOUT and PULSE from running.

---

## Step 4 — Get Pinterest API Access

1. Go to **developers.pinterest.com**
2. Sign in with your Pinterest account (the FocusFlow one)
3. Click **My Apps → Create app**
4. Fill in:
   - **App name:** FocusFlow Marketing Agent
   - **App description:** Automated research and posting for FocusFlow products
4. Click **Create**
5. In your app → **Configure → Redirect URIs** → add `https://localhost`
6. Get your access token:
   - Click **Generate access token** in your app dashboard
   - Select scopes:
     - `boards:read`
     - `pins:read`
     - `pins:write`
     - `user_accounts:read`
   - Click **Generate**
   - Copy the token → `PINTEREST_ACCESS_TOKEN`

---

## Step 5 — Get SerpAPI Key (Google Trends)

SerpAPI is free for 100 searches/month — more than enough for SCOUT.

1. Go to **serpapi.com**
2. Click **Sign Up** → use your email
3. Verify your email
4. Go to **Dashboard → API Key**
5. Copy your key → `SERPAPI_KEY`

Free plan: 100 searches/month. SCOUT runs 8 niches × 4 sources = ~32 searches/week.
You'll stay on free tier indefinitely.

---

## Step 6 — Build Your .env File

1. Open Terminal
2. Navigate to the repo:
   ```bash
   cd ~/focusflow-marketing
   ```
3. Copy the template:
   ```bash
   cp .env.example .env
   ```
4. Open `.env` in TextEdit or any editor:
   ```bash
   open -e .env
   ```
5. Fill in every value you collected in Steps 1–5
6. Save and close

---

## Step 7 — Install Dependencies

```bash
cd ~/focusflow-marketing
pip3 install -r requirements.txt
```

---

## Step 8 — Test Each Agent (Dry Run First — Always)

### Test SCOUT
```bash
cd ~/focusflow-marketing
python3 agents/scout/run_scout.py --dry-run
```
You should see a formatted research report printed to the terminal.

### Test PULSE
```bash
python3 agents/pulse/run_pulse.py --dry-run
```
You should see yesterday's Etsy stats and Meta Ads metrics printed.

If anything shows an error, check:
- Is the relevant API key in `.env`?
- Copy the exact error message and send it to VOLT to fix

---

## Step 9 — Push to GitHub (Private Repo)

1. Go to **github.com/browell717-cyber**
2. Click **New repository**
3. Fill in:
   - **Repository name:** focusflow-marketing
   - **Visibility:** Private ✅
   - **Initialize:** No (we already have files)
4. Click **Create repository**
5. Copy the repo URL shown on the next page
6. In Terminal:
   ```bash
   cd ~/focusflow-marketing
   git init
   git checkout -b main
   git add .
   git commit -m "init: focusflow-marketing agent suite — SCOUT + PULSE"
   git remote add origin https://github.com/browell717-cyber/focusflow-marketing.git
   git push -u origin main
   ```

> ⚠️ `.env` is in `.gitignore` — credentials will NOT be pushed to GitHub. Verify with:
> ```bash
> cat .gitignore  # should show .env
> ```

---

## Step 10 — Schedule the Agents

To run automatically, use cron on your Mac:

```bash
crontab -e
```

Add these two lines:
```
# SCOUT — every Monday at 6 AM CT
0 6 * * 1 cd /Users/benrowell/focusflow-marketing && python3 agents/scout/run_scout.py >> logs/scout_cron.log 2>&1

# PULSE — every day at 7 AM CT
0 7 * * * cd /Users/benrowell/focusflow-marketing && python3 agents/pulse/run_pulse.py >> logs/pulse_cron.log 2>&1
```

Save and exit (`:wq` in vim, or `Ctrl+X` in nano).

---

## What's Next

| Week | What VOLT Builds |
|---|---|
| This week | SCOUT + PULSE running on schedule |
| Week 2 | CREATOR agent (Canva auto-content) |
| Week 3 | LAUNCHPAD agent (Meta + Pinterest publishing) |
| Week 4 | First live ad campaign, full funnel active |

Questions or errors → paste the error message and tell VOLT.
