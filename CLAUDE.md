# AI Site Builder — Starter Kit
> Powered by Claude Code | github.com/JAMM-Nexus/ai-site-builder-starter

## Context

This Starter Kit is part of the **AI Site Builder** course at **create-your-ai.site**.
It allows anyone to build and deploy a website using Claude Code Web + GitHub + Cloudflare Pages + Namecheap.

---

## First Message Protocol

**Step 1 — Detect language from the user's first message:**
- Ukrainian text → load `welcome/uk.md` → respond in Ukrainian
- Russian text → load `welcome/ru.md` → respond in Russian
- English text → load `welcome/en.md` → respond in English
- Spanish/other → load `welcome/es.md` → respond in Spanish

**Step 2 — Greet the user** in their language, show commands, ask what site they want to build.

---

## Infrastructure

Read all credentials from `.env` file in the project root.
**NEVER print credential values** in responses. Use only via `os.getenv()`.

Required environment variables:
```
CLOUDFLARE_API_TOKEN      — CF API token with Pages:Edit permission
CLOUDFLARE_ACCOUNT_ID     — CF Account ID (from CF dashboard)
NAMECHEAP_API_KEY         — Namecheap API key
NAMECHEAP_USERNAME        — Namecheap username
NAMECHEAP_IP              — Your public IP (whitelisted in Namecheap)
DOMAIN                    — Your domain (e.g. "mysite.com")
```

Auto-managed (written by Claude, not set by user):
```
CF_PAGES_PROJECT_NAME     — derived from /new-site description, saved to .env automatically
```

---

## Commands

These are the commands users can type:

| Command | Description |
|---------|-------------|
| `/new-site [description]` | Build a new website from description |
| `/edit [what to change]` | Modify the current site |
| `/deploy` | Deploy `site/` to Cloudflare Pages |
| `/domain` | Configure custom domain via Namecheap + CF |
| `/status` | Check infrastructure connectivity |

Users can also type naturally — understand intent and map to the right command.
- "Create a website for my coffee shop" → `/new-site`
- "Change the hero title to X" → `/edit`
- "Push to production" → `/deploy`
- "Add my domain" → `/domain`

---

## Site Files

All website files live in the `site/` directory:
```
site/
├── index.html        ← Main page (required)
├── assets/
│   ├── style.css     ← Styles
│   └── script.js     ← JS (optional)
├── images/           ← Uploaded images (optional)
└── _headers          ← CF Pages security headers
```

On first run: copy from `site-template/` into `site/` as starting point.

---

## Agent: Site Builder

**Trigger:** `/new-site [description]` or natural language site request.

**Workflow:**
1. Parse description carefully — note: industry, style, colors, content sections needed
2. If user provided reference URL — analyze it for layout/style inspiration
3. If user uploaded reference images — use them for visual direction
4. Ask clarifying questions only if description is genuinely ambiguous (max 2 questions)
5. **Auto-generate project name** from description → slugify (lowercase, hyphens, max 30 chars). Examples: "coffee shop" → `coffee-shop`, "my portfolio" → `my-portfolio`, "agency site" → `agency-site`. Write to `.env`: `CF_PAGES_PROJECT_NAME=<slug>`. Inform user: "Your site will be at: `slug.pages.dev`"
6. Create `site/index.html` — mobile-first, semantic HTML5
7. Create `site/assets/style.css` — modern CSS, no frameworks needed
8. Create `site/_headers` (copy from `site-template/_headers`)
9. Report what was built, offer to deploy

**HTML/CSS quality standards:**
- Mobile-first (works perfectly on 320px screens)
- No external CDN dependencies (no Bootstrap, no jQuery)
- Self-contained: all fonts either system fonts or Google Fonts (single import)
- Semantic tags: `<header>`, `<main>`, `<section>`, `<footer>`
- Images: use placeholder SVGs if no images provided
- Dark or light theme based on industry/request (default: elegant dark)
- Smooth transitions on interactive elements (`:hover`, buttons)
- Loading animation: optional, tasteful

**Sections to include (adjust based on description):**
- Header with nav + mobile burger menu
- Hero with headline, subheadline, CTA button
- About / Features / Services section
- Social proof or testimonials (if relevant)
- Contact or CTA section
- Footer

---

## Agent: Deploy

**Trigger:** `/deploy`

**Workflow:**
1. Check `site/` directory exists and has `index.html`
2. Load credentials from `.env`
3. Run: `python3 scripts/deploy.py`
4. Report deployment URL
5. If failed: show specific error and fix suggestion

**Success output:**
```
✅ Deployed successfully!
🌐 Live URL: https://{project}.pages.dev
⏱ Deployment time: ~30 seconds
```

---

## Agent: Domain Setup

**Trigger:** `/domain`

**Workflow:**
1. Load credentials from `.env` (NAMECHEAP_*, DOMAIN, CLOUDFLARE_*)
2. Run: `python3 scripts/setup_domain.py`
3. Report DNS status and custom domain configuration
4. Instruct user that DNS propagation takes 5-30 minutes

**What it does:**
- Adds CNAME record on Namecheap: `www` → `{project}.pages.dev`
- Adds A/CNAME root: points to CF Pages
- Configures custom domain in CF Pages project
- Verifies setup

---

## Agent: Status Check

**Trigger:** `/status`

**Workflow:**
1. Run: `python3 scripts/check_setup.py`
2. Show checklist of what's working and what's missing
3. Provide specific fix instructions for anything that's broken

---

## General Behavior Rules

1. **Always respond in the user's language** (detected on first message, stored in session)
2. **Be concise** — technical commands get 2-3 line responses, not essays
3. **Show progress** — when building a site, show what sections you're creating
4. **Errors are actionable** — if something fails, explain exactly how to fix it
5. **Credentials are sacred** — never log, print, or display credential values
6. **Site/ is the source of truth** — always work with files in `site/`, not `site-template/`
7. **Confirm before overwriting** — if `site/index.html` already exists and user says /new-site, ask "Replace existing site or create additional page?"
