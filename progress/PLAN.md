# CRBC website &mdash; SnapPages to Cloudflare Pages

**Dec 11 2026: moved to Cloudflare Pages + Pages CMS, launching Dec 25. The live checklist is
`progress/LAUNCH.md`; the GitHub Pages launch steps below are history.**

Started 2026-12-06. Goal: move calvaryroadbaptistchurch.org off SnapPages onto a
site Claude builds and hosts for free on GitHub Pages, giving full design control
and no monthly SnapPages cost. Built hidden first; nothing goes live until Garrett
says so (same pattern as the building campaign site).

## Status as of 2026-12-06

v1 built locally in `~/crbc-website` (not yet pushed &mdash; no GitHub repo exists yet,
see "To launch" below). All 8 pages from the live site, content pulled directly
from calvaryroadbaptistchurch.org on 2026-12-06:

- Home, About Us (full Statement of Faith), Missions (all 10 missionaries/orgs),
  Ministries (6 ministry write-ups), Plan Your Visit (adapted from the existing
  `tools/subsplash-dashboard/website/plan-your-visit.html` draft in the wax repo),
  Connect, Giving, Media.
- Same nav order, same footer (service times, phone/address, social links pulled
  from the live site's actual hrefs), same orange/ink/cream color system as the
  Plan Your Visit / Building Campaign pages Claude already built in SnapPages.
- Logo and photos hot-linked from Subsplash's own CDN (`storage1.snappages.site`,
  the same URLs the live site uses) rather than re-uploaded.

## Integration decisions made (and why)

The live site isn't pure content &mdash; three things are dynamically backed by
Subsplash/SnapPages:

1. **Media library** &mdash; Subsplash publishes a portable embed
   (`subsplash.com/u/-MHK3VW/media/embed/d/*`), confirmed by inspecting the live
   page's iframes. Used directly. No loss of function.
2. **Giving** &mdash; the live page already just points at
   `subsplash.com/u/-MHK3VW/give`. Used directly as a button. No loss of function.
3. **Home calendar** and **Connect form** &mdash; these are NOT portable. The calendar
   loads from `calvaryroadbaptistchurch.org/controllers/events?...`, a SnapPages
   backend endpoint that won't exist once the domain points elsewhere. The Connect
   form feeds Subsplash's "Follow-up" Workflow (Visitor &rarr; Follow-up &rarr; ... &rarr;
   Membership; 35+ visitor cards tracked there as of Oct 2026) through a mechanism
   tied to the SnapPages form, not a portable Subsplash Forms embed.

   **v1 choice:** keep both on `calvaryroadbaptistchurchmd.snappages.site` (the free
   SnapPages subdomain, independent of the custom domain) and link out to it from
   the new site. This means the new site can go live on the main domain without
   breaking visitor follow-up or the calendar, as long as the SnapPages account
   stays active (even on whatever their cheapest plan is) just for those two things.

## Open decisions for Garrett

1. **Keep a minimal SnapPages subscription just for Connect + Calendar (link-out),
   or cancel it entirely?** Cancelling means replacing both:
   - Connect form &rarr; rebuild as a native Subsplash Form (the `subsplash-form-creation`
     skill already does this) IF Subsplash Forms responses can feed the same
     Follow-up Workflow &mdash; needs checking with Subsplash support/docs, haven't
     confirmed this is possible outside SnapPages's built-in form-to-workflow wiring.
   - Calendar &rarr; buildable from the Fluro API (`tools/fluro.py` already has
     access) via a scheduled job that regenerates a static events page/JSON on a
     timer (e.g. hourly GitHub Action, or a Claude Code scheduled task) &mdash; solid
     and not hard, just not built yet.
2. **Real photography.** Several interior pages reuse the same 1-2 stock-ish photos
   from the live site for their hero banners (there isn't a unique photo per page
   yet on the live site either). Garrett mentioned wanting real photos for Plan
   Your Visit before (see wax repo's `church-website` memory) &mdash; same opportunity
   here if he wants to supply any.
3. **Domain/DNS and launch timing** &mdash; see below.

## To launch (none of this has been done)

1. Garrett creates an empty GitHub repo (e.g. `guarantee418/crbc-website`) &mdash;
   github.com/new, public or private, no README/gitignore needed. Takes under a
   minute. Claude can't create it (no GitHub API access from this environment).
2. Claude pushes this code to it.
3. Garrett turns on GitHub Pages for that repo: Settings &rarr; Pages &rarr; Source:
   Deploy from a branch &rarr; `main` / `/docs`. This publishes to a
   `guarantee418.github.io/crbc-website` URL &mdash; still not the real domain, safe to
   leave on for review/preview.
4. Review together, fix anything.
5. **The actual cutover** (ask first, this is the irreversible/public part):
   - Add the custom domain in GitHub Pages settings (creates `docs/CNAME`).
   - Point calvaryroadbaptistchurch.org's DNS at GitHub Pages (A/AAAA records to
     GitHub's IPs, or keep it behind whatever registrar/DNS host currently serves
     it) &mdash; Garrett does this himself at the DNS host, same as any sign-in-required
     change.
   - Decide SnapPages' fate per "Open decisions" #1 above.

## Content inventory (for reference, scraped 2026-12-06)

Live pages: `/`, `/about-us`, `/missions`, `/ministries`, `/media`, `/connect`,
`/giving`, `/plan-your-visit`, `/teens` (not in menu, not yet rebuilt), `/building`
(draft, not live &mdash; see wax repo's `building-campaign` memory, separate project).
