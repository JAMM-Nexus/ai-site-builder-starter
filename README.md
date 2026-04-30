# AI Site Builder — Starter Kit

> Build any website in minutes using Claude AI.  
> Course: [AI Site Builder Mini-Course](https://create-your-ai.site)

## Quick Start (5 steps)

### Step 1 — Import this repository as Private
Go to [github.com/new/import](https://github.com/new/import), paste `https://github.com/JAMM-Nexus/ai-site-builder-starter`, set visibility to **Private**, click **Begin import**.

### Step 2 — Connect to Claude Code Web
1. Go to [claude.ai/code](https://claude.ai/code)
2. Connect your GitHub account
3. Select your imported repository
4. Claude will read `CLAUDE.md` and introduce itself in your language

### Step 3 — Configure credentials

> ⚠️ **Make your repository Private first!**  
> GitHub → Settings → Danger Zone → Change visibility → Private

Open `.env` in your repository and fill in your credentials:

| Variable | Where to get it |
|----------|----------------|
| `CLOUDFLARE_API_TOKEN` | [dash.cloudflare.com](https://dash.cloudflare.com) → account icon → Profile → API Tokens |
| `CLOUDFLARE_ACCOUNT_ID` | CF Dashboard → account icon → Copy account ID |
| `NAMECHEAP_API_KEY` | [namecheap.com](https://namecheap.com) → Profile → Tools → API Access |
| `NAMECHEAP_USERNAME` | Your Namecheap username |
| `NAMECHEAP_IP` | Your public IP ([whatismyip.com](https://whatismyip.com)) — must be whitelisted in Namecheap |
| `DOMAIN` | Your domain, e.g. `mysite.com` |

### Step 4 — Verify setup
In Claude Code Web, type:
```
/status
```
Claude will check all credentials and tell you if anything's missing.

### Step 5 — Build your first site
```
/new-site [description of your website]
```

Example:
```
/new-site Coffee shop landing page, minimalist dark style,
menu section, contact form, warm amber accent color
```

---

## Commands

| Command | Description |
|---------|-------------|
| `/new-site [description]` | Build a new website from scratch |
| `/edit [what to change]` | Modify the current site |
| `/deploy` | Deploy to Cloudflare Pages |
| `/domain` | Connect your Namecheap domain |
| `/status` | Check credentials and setup |

---

## How It Works

```
You type a prompt
     ↓
Claude creates site/index.html + assets
     ↓
/deploy → scripts/deploy.py → Cloudflare Pages API
     ↓
Live site on {project}.pages.dev
     ↓
/domain → scripts/setup_domain.py → Namecheap DNS + CF custom domain
     ↓
Live site on your-domain.com ✅
```

---

## File Structure

```
ai-site-builder-starter/
├── CLAUDE.md              ← AI instructions (don't edit)
├── .env                   ← Your credentials (repo must be private!)
├── scripts/
│   ├── deploy.py          ← Cloudflare Pages deploy
│   ├── setup_domain.py    ← Domain configuration
│   └── check_setup.py     ← Setup verification
├── welcome/               ← Onboarding messages (4 languages)
├── site-template/         ← Starter HTML/CSS template
└── site/                  ← Your generated website (git-ignored)
```

---

## Requirements

- Python 3.8+
- `pip install -r scripts/requirements.txt`
- Node.js (optional, for faster deploys via wrangler)

---

## Languages

Claude detects your language automatically from your first message:
- 🇺🇦 Ukrainian
- 🇷🇺 Russian  
- 🇬🇧 English
- 🇪🇸 Spanish

---

## Course

This Starter Kit is part of the **AI Site Builder** course.  
Full step-by-step instructions: [create-your-ai.site](https://create-your-ai.site)

---

*Built with ❤️ by JAMM | [jamm.community](https://jamm.community)*
