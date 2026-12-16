# Christmas Day launch (Dec 25 2026)

Goal: calvaryroadbaptistchurch.org shows the new site on Christmas Day without Garrett working that day.
Everything is set up and approved ahead; the switch itself is one scheduled run of
`.github/workflows/go-live.yml` (`tools/go_live.py switch`). SnapPages stays paid and in place as the fallback
(`tools/go_live.py rollback` puts it back in about a minute).

## Steps

| # | Step | Who | Status |
|---|------|-----|--------|
| 1 | Refit the site: own images, content in `content/*.yml`, Pages CMS (`.pages.yml`), Cloudflare deploy workflow, `/teens` page, old-address redirects, sitemap | Claude | Done (this PR) |
| 2 | Sign in to Cloudflare (account guarantee418@gmail.com) | Garrett | Done Dec 16 (MacBook Pro) |
| 3 | Add zone calvaryroadbaptistchurch.org to Cloudflare (free plan) and copy every record below, all DNS only (grey cloud). Changes nothing live. | Claude | Done Dec 16: zone pending, 17 records |
| 4 | Make one API token: Pages Edit + DNS Edit for this zone only. Stored as repo secrets CLOUDFLARE_API_TOKEN, CLOUDFLARE_ACCOUNT_ID. | Garrett + Claude | Done Dec 16 (token "crbc-website deploy and go-live", no expiry) |
| 5 | Merge this PR: first deploy makes the preview at https://crbc-website.pages.dev | Garrett OKs | |
| 6 | Review the preview | Garrett | |
| 7 | **Change nameservers** at Squarespace Domains to Cloudflare's two. Site, email and Servants keep working exactly as now. Wait for Cloudflare to say "Active". | Garrett OKs, then Claude or Garrett | |
| 8 | Run go-live in `check` mode (changes nothing, proves the token and zone) | Claude | |
| 9 | Garrett approves the exact switch time; Claude adds the schedule to go-live.yml | Garrett OKs | |
| 10 | Dec 25: scheduled `switch`. Claude checks afterwards and reports. | automatic | |

Do 7 by about Dec 18 so a week passes on Cloudflare before the switch.

## Cloudflare (set up Dec 16 2026)

Account 63b9bf16df89f1e7ef1da488194a9c94 (guarantee418@gmail.com). Zone calvaryroadbaptistchurch.org, Free plan,
status pending. Nameservers to set at Squarespace (step 7): **alexa.ns.cloudflare.com** and **paul.ns.cloudflare.com**.

## Current DNS (read 2026-12-11 from public DNS; Cloudflare's import will also scan)

Nameservers now: ns01-04.squarespacedns.com **and** dns1-4.p01.nsone.net (both answer the same).
Registrar: Squarespace Domains.

| Name | Type | Value | Keep as |
|------|------|-------|---------|
| @ | A | 35.164.64.246 (SnapPages) | DNS only until the switch |
| www | A | 35.164.64.246 (SnapPages) | DNS only until the switch |
| @ | MX | 1 aspmx.l.google.com; 5 alt1/alt2.aspmx.l.google.com; 10 alt3/alt4.aspmx.l.google.com | as is |
| @ | MX | 10 mx00.1and1.com; 10 mx01.1and1.com | as is (mixed with Google today; not ours to fix in this move) |
| @ | TXT | v=spf1 include:squarespace-mail.com ~all | as is |
| @ | TXT | google-site-verification=1ZAp0ZsoJYvDgGaKMkunK0C-x_a4SheZz-deyRF4K18 | as is |
| @ | TXT | google-site-verification=uxzi4aK1yJJ-alpsgjx6RPEKykUSs_iS1lT2FYshx50 | as is |
| servants | CNAME | crbc-servants.pages.dev | DNS only (Servants app) |
| autodiscover | CNAME | adsredir.1and1.info | as is |
| _domainconnect | CNAME | _domainconnect.domains.squarespace.com | as is |
| _dmarc | TXT | v=DMARC1; p=none | as is (found by Cloudflare's scan) |
| squarespace._domainkey | CNAME | squarespace-domainkey.squarespace-mail.com | as is (found by Cloudflare's scan) |

Before step 7, compare Cloudflare's imported list with this table and with Squarespace's DNS page (it may hold
records public lookups can't list, e.g. DKIM keys).

## What changes on Dec 25 (only this)

- `@` and `www`: A 35.164.64.246 → CNAME crbc-website.pages.dev (proxied), and both added as custom domains on the
  Pages project. Nothing else.

## Still served by SnapPages after launch (keep the subscription)

- Connect Card: https://calvaryroadbaptistchurchmd.snappages.site/connect (feeds the Subsplash Follow-up workflow)
- Full calendar: https://calvaryroadbaptistchurchmd.snappages.site/ (Servants' calendar and the calendar sync read
  the SnapPages feed too)
- `/servants` on the new site sends people to servants.calvaryroadbaptistchurch.org.
