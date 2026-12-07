# Calvary Road Baptist Church &mdash; website

The replacement for calvaryroadbaptistchurch.org (currently SnapPages), built as a
plain static site so it can be hosted free on GitHub Pages instead.

## How it's built

- `templates/*.html` &mdash; one Jinja2 template per page (shares `templates/base.html` for
  the header/nav/footer).
- `assets/` &mdash; CSS (no build step, no framework).
- `build.py` &mdash; renders the templates into `docs/`, which is what GitHub Pages serves
  (Settings &rarr; Pages &rarr; Deploy from branch &rarr; `main` / `docs`).

To make a change: edit something in `templates/` or `assets/`, then:

```bash
python3 build.py
```

and commit both your edit and the regenerated `docs/` folder. Pages picks it up within
a minute or two of the push.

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
