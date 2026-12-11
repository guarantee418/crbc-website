# Calvary Road Baptist Church &mdash; website

The replacement for calvaryroadbaptistchurch.org (currently SnapPages), built as a
plain static site hosted free on Cloudflare Pages (project `crbc-website`). Launch plan: `progress/LAUNCH.md`.

## How it's built

- `templates/*.html` &mdash; one Jinja2 template per page (shares `templates/base.html` for
  the header/nav/footer).
- `assets/` &mdash; CSS (no build step, no framework).
- `content/*.yml` &mdash; the words that change (service times, phone, missionaries, ministries,
  teens page). Editors change these in **Pages CMS** (app.pagescms.org, set up by `.pages.yml`).
- `build.py` &mdash; renders templates + content into `docs/`.
- `.github/workflows/deploy.yml` &mdash; on every push to `main` (including Pages CMS saves) builds and
  publishes to Cloudflare Pages. Needs repo secrets `CLOUDFLARE_API_TOKEN`, `CLOUDFLARE_ACCOUNT_ID`.
- `.github/workflows/go-live.yml` + `tools/go_live.py` &mdash; point the domain at the new site, or back
  at SnapPages (only the `@` and `www` records).

`docs/` is still committed so the old github.io preview keeps working; run `python3 build.py` and commit it
until that preview is turned off.

## What's still backed by Subsplash

Moving the *pages* to GitHub doesn't require moving everything the church runs on
Subsplash. For now:

- **Media** (`media.html`) embeds Subsplash's own public media player
  (`subsplash.com/u/-MHK3VW/media/embed/...`) &mdash; same sermons, updates itself.
- **Giving** (`giving.html`) links out to `subsplash.com/u/-MHK3VW/give` &mdash; Subsplash's
  secure giving page.
- **Connect** (`connect.html`) and the **home calendar** currently link out to the
  existing SnapPages site (`calvaryroadbaptistchurchmd.snappages.site`), because those
  are wired into Subsplash Workflows (the Follow-up pipeline) and SnapPages' own event
  feed in a way that isn't portable to a plain static page. See `progress/PLAN.md` for
  the options if the church wants those fully independent later.

## Going live

See `progress/PLAN.md` for the launch checklist (DNS, GitHub Pages custom domain,
what happens to SnapPages). Nothing here is public until GitHub Pages is turned on
for this repo *and* the domain is pointed at it &mdash; until then this only exists as a
private repo and a local preview.
