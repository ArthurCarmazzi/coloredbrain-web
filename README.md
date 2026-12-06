# Colored Brain website

Node.js (Express) server for the Colored Brain marketing site (app.coloredbrain.com is the separate CBCI app). The pages are plain HTML and CSS in `public/`; `server.js` serves them with clean URLs and is the place to add dynamic features later (affiliate pages, Whop or Stripe webhooks).

| URL | Audience | Job |
|---|---|---|
| `/` | Individuals with a coach code, team leaders, HR | Take the CBCI, see the four processes, connect a team, buy codes and AI plans |
| `/pricing` | Buyers | Code packs and AI plans; every buy button goes to app.coloredbrain.com checkout |
| `/trainers` | Coaches, trainers, consultants | The team-not-person premise, Predictive Psychology AI, client flow, three certification tiers, payback calculator |
| `/webinar` | Coaches, trainers, consultants (paid ads) | Client Magnet Masterclass registration (23, 24 and 27 Nov 2026); WebinarJam form embedded, Kartra form "CBCI WEBINAR" is the demo's opt in |
| `/webinar-thanks` | Masterclass registrants (hidden, noindex) | WebinarJam "thank you page" destination: fires Meta Lead + CompleteRegistration, pushes the free CBCI, add to calendar links for 23, 24 and 27 Nov |
| `/vip-welcome` | $15 VIP buyers only (hidden, noindex) | Kartra checkout success page: fires Meta Purchase ($15), holds the private WhatsApp circle link. Never link it from a public page |
| `/demo` | Ad traffic, lead magnet | The $10 Million Question: 5 question Emotional Drives demo, drive map, sample team prediction, opt in to Kartra then WebinarJam |
| `/four-brains` | LinkedIn and Instagram traffic, HR and team leaders | Four Brains, One Message: animated demo of how four Brain Colors hear one message, an Emotional Drives picker, and a type your own message box answered by AI (`api/four-brains.js`) |
| `/team-simulator` | LinkedIn and ad traffic | Solo personality test vs Colored Brain team lens simulator (Brain Color HOW plus Emotional Drives WHY), 36 second video, links to `/` and `/demo` |
| `/ai-culture-mixer` | LinkedIn traffic, leaders and coaches | What kind of AI culture leader are you simulator: 10 first person sliders reveal one of 5 leader types (Judge to Leader Maker) and the culture it builds, plus a 5 type comparison table and a move to the next type, CTA to the AI Culture Pulse |
| `/simulators` | Search, AI crawlers, LinkedIn | Index of the three free simulators (Four Brains, Team Simulator, AI Culture Leader) with a short why simulators block and links to `/`, `/trainers` and the AI Culture Pulse. The old `/toys` address redirects here (301 in `server.js` and `public/.htaccess`, plus a noindex meta refresh fallback page at `public/toys.html`) |
| `/intro` | Whop buyers (hidden) | Copy of the home page with a Special Introductory Offer banner, no Classic CBCI button, buy buttons pointing to Whop. Not linked from any menu, noindex; share the direct URL only |

Old `.html` links (e.g. `/pricing.html`) redirect permanently to the clean URL. Unknown URLs get a branded 404 page. `/healthz` returns `{"ok":true}` for uptime checks.

## Run it locally

```
npm install
npm start          # http://localhost:3000
npm run dev        # restarts on file changes
```

Set `PORT` to change the port.

## Four Brains AI box (environment variables)

The typing box on `/four-brains` only appears when the server has an AI key. Set these in Hostinger (hPanel, Node.js app, environment variables), never in this repo:

| Variable | Needed | What it does |
|---|---|---|
| `ANTHROPIC_API_KEY` | Yes | The AI key. Without it the box stays hidden and the three examples still work |
| `FOUR_BRAINS_MODEL` | No | Model name. Defaults to the cheapest one, `claude-haiku-5-5` |
| `FOUR_BRAINS_PER_VISITOR` | No | Typed messages per visitor per day. Default 6 |
| `FOUR_BRAINS_DAILY_CAP` | No | Typed messages per day across everyone. Default 400 |

The box needs the Node server, so it never appears on the GitHub Pages copy.

## Deploy to Hostinger (Cloud hosting, Node.js app)

1. hPanel → Websites → your site → **Node.js** (or Advanced → Node.js), create an application:
   - Node version: 18 or newer
   - Application root: the folder you deploy this repo into
   - Startup file: `server.js`
2. Get the code there: connect this GitHub repo in hPanel (Git → repository `ArthurCarmazzi/coloredbrain-web`, branch `main`), or upload the files. Do not upload `node_modules`.
3. Run **npm install** from the Node.js panel, then **Start/Restart** the app. Hostinger sets `PORT` itself.
4. Add the domain `home.coloredbrain.com` to that website in hPanel and issue the free SSL there.
5. DNS (SiteGround zone editor for coloredbrain.com): delete the `home` CNAME that points to `arthurcarmazzi.github.io`, then add an A record `home` pointing to the Hostinger server IP shown in hPanel.
6. In GitHub → Settings → Pages, remove the custom domain so GitHub stops claiming it.

After any change: push to `main`, then pull/redeploy and restart the app in hPanel.

## GitHub Pages (until Hostinger is live)

`.github/workflows/pages.yml` still publishes `public/` to GitHub Pages on every push, so home.coloredbrain.com keeps working during the move. Delete the workflow once Hostinger serves the domain.

## Structure

```
server.js            Express server: clean URLs, redirects, headers, 404
package.json         dependencies and npm scripts
public/index.html    client-facing home
public/pricing.html  pricing page
public/trainers.html practitioner landing page
public/intro.html    hidden Whop offer page (Whop links in the WHOP list at the bottom)
public/webinar.html  masterclass registration page (dates and times in the hero and sessions blocks)
public/team-simulator.html  solo vs team simulator (video in public/video/, share image public/img/team-simulator-og.jpg)
public/ai-culture-mixer.html  AI culture leader type simulator (inline CSS and JS; video public/video/ai-culture-leader-types.mp4, poster public/img/ai-culture-leader-poster.jpg, share image public/img/ai-culture-mixer-share.jpg)
public/simulators.html  index page for the three free simulators
public/toys.html  tiny fallback for the old /toys address (meta refresh to /simulators, noindex)
public/.htaccess  301 from /toys and /toys.html to /simulators for hosts that read .htaccess (touches nothing else)
public/robots.txt, public/sitemap.xml, public/llms.txt  crawler files (sitemap lists only indexable pages; update lastmod when you change a page)
public/demo.html     Emotional Drives demo and opt in (Kartra action URL and WebinarJam link at the top of the script)
public/css/site.css  all styles; design tokens at the top, dark theme included
public/img/          logo, brain illustrations, book cover, trainer kit, seals
```

## Rules baked into the copy

- Process names: Green = Chaotic, Red = Linear, Purple = Relational, Blue = Intuitive. Same as the app's dashboard. Colors #22C55E #EF4444 #A855F7 #3B82F6.
- The AI is called Predictive Psychology AI on the site.
- Prices match app.coloredbrain.com as of 26 Sep 2026. The "50% off until 19 October" badge in `public/index.html` and `public/intro.html` must be removed after that date.
- No dashes in copy. Commas, colons or full stops.
- Nothing claims an outcome the assessment alone doesn't produce; client program results are labelled as such.

## Open items before launch

- Paste the 11 Whop checkout URLs into the `WHOP` list at the bottom of `public/intro.html`. Until then those buttons fall back to the pricing section.
- When the home page changes, update `public/intro.html` to match (it is a copy, not a template).

- Seven `[confirm]` tags on `trainers.html` (certification format, duration, AI inclusion per tier, upgrade policy, accreditation wording).
- Certification buttons link to home.coloredbrain.com/certification, whose detail pages are empty. Point them at real checkout when it exists.
- Ritz-Carlton quote: confirm permission.
- Technip / Genting / Goody figures: attribute or trim.
- Add a photo of Arthur to the proof section.

## Editing

Edit the HTML directly. Sections are marked with `<!-- COMMENTS -->`. The Situation Simulator demo, billing toggle, mobile menu and payback calculator are small inline scripts at the bottom of each page.

## Masterclass dashboard (private)

`/admin/masterclass` shows live registrations from the WebinarJam API: real registrants (team, tests and throwaway emails filtered out), sign ups per day, target markets (Singapore, Malaysia, Gulf), utm sources, attendance per session and the full registrant list. It is password protected and never indexed.

It needs two environment variables set in hPanel (Node.js app → Environment variables), never in this repo:

| Variable | Value |
|---|---|
| `WJ_API_KEY` | WebinarJam API key (WebinarJam → My account → API) |
| `DASH_PASSWORD` | Any strong password. Log in with any username plus this password |

Optional: `WJ_WEBINAR_ID` (defaults to 259). Restart the app after adding them.
