#!/usr/bin/env python3
"""Points calvaryroadbaptistchurch.org at the new site on Cloudflare Pages, or back at SnapPages.

Runs in GitHub Actions (.github/workflows/go-live.yml). Needs, as repository secrets:
  CLOUDFLARE_API_TOKEN  token with Account > Cloudflare Pages > Edit and
                        Zone > DNS > Edit (zone calvaryroadbaptistchurch.org only)
  CLOUDFLARE_ACCOUNT_ID the Cloudflare account id

  python3 tools/go_live.py check     # read-only: shows what would change, tests the token
  python3 tools/go_live.py switch    # new site goes live on the domain and www
  python3 tools/go_live.py rollback  # domain and www point back at SnapPages

Only the two website records (@ and www) are touched. Email (MX, SPF, Google
verification), servants, autodiscover and every other record are left alone.
"""
import json
import os
import sys
import time
import urllib.error
import urllib.request

ZONE = "calvaryroadbaptistchurch.org"
PROJECT = "crbc-website"
PAGES_HOST = f"{PROJECT}.pages.dev"
SNAPPAGES_IP = "35.164.64.246"  # what @ and www point at on SnapPages (checked 2026-12-11)
NAMES = [ZONE, f"www.{ZONE}"]
API = "https://api.cloudflare.com/client/v4"


def call(method, path, body=None):
    req = urllib.request.Request(
        API + path, method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={"Authorization": "Bearer " + os.environ["CLOUDFLARE_API_TOKEN"],
                 "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        data = json.loads(e.read() or b"{}")
        raise SystemExit(f"{method} {path} failed ({e.code}): {data.get('errors')}")


def zone_id():
    res = call("GET", f"/zones?name={ZONE}")["result"]
    if not res:
        raise SystemExit(f"Zone {ZONE} is not in this Cloudflare account yet.")
    z = res[0]
    print(f"zone {ZONE}: status {z['status']}, nameservers {z.get('name_servers')}")
    if z["status"] != "active":
        raise SystemExit("The zone isn't active yet (nameservers not switched to Cloudflare). Stopping.")
    return z["id"]


def web_records(zid):
    out = {}
    for name in NAMES:
        recs = call("GET", f"/zones/{zid}/dns_records?name={name}")["result"]
        out[name] = [r for r in recs if r["type"] in ("A", "AAAA", "CNAME")]
    return out


def show(records):
    for name, recs in records.items():
        for r in recs:
            print(f"  {name} {r['type']} {r['content']} proxied={r['proxied']}")


def set_record(zid, name, existing, rtype, content, proxied):
    for r in existing[1:]:
        call("DELETE", f"/zones/{zid}/dns_records/{r['id']}")
    body = {"type": rtype, "name": name, "content": content, "proxied": proxied, "ttl": 1}
    if existing:
        call("PUT", f"/zones/{zid}/dns_records/{existing[0]['id']}", body)
    else:
        call("POST", f"/zones/{zid}/dns_records", body)
    print(f"  set {name} {rtype} {content} proxied={proxied}")


def pages_domains(acct):
    return {d["name"]: d for d in call("GET", f"/accounts/{acct}/pages/projects/{PROJECT}/domains")["result"]}


def check_site(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "crbc-go-live-check"})
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read().decode("utf-8", "replace")
        return r.status, ("snappages" in body.lower())
    except Exception as e:  # noqa: BLE001
        return str(e), None


def main(mode):
    acct = os.environ["CLOUDFLARE_ACCOUNT_ID"]
    zid = zone_id()
    recs = web_records(zid)
    print("website records now:")
    show(recs)
    domains = pages_domains(acct)
    print(f"Pages project {PROJECT} custom domains: " + (", ".join(f"{n} ({d['status']})" for n, d in domains.items()) or "none"))
    status, snap = check_site(f"https://{PAGES_HOST}/")
    print(f"https://{PAGES_HOST}/ answers {status}")
    if status != 200:
        raise SystemExit("The new site itself isn't answering. Stopping.")

    if mode == "check":
        print("check only: nothing changed")
        return
    if mode == "switch":
        for name in NAMES:
            if name not in domains:
                call("POST", f"/accounts/{acct}/pages/projects/{PROJECT}/domains", {"name": name})
                print(f"  added custom domain {name} to Pages")
            set_record(zid, name, recs[name], "CNAME", PAGES_HOST, True)
    elif mode == "rollback":
        for name in NAMES:
            set_record(zid, name, recs[name], "A", SNAPPAGES_IP, False)
    else:
        raise SystemExit(f"unknown mode {mode}")

    # Wait for the change to show (Pages certificates can take a few minutes).
    deadline = time.time() + 15 * 60
    while time.time() < deadline:
        time.sleep(30)
        results = {n: check_site(f"https://{n}/") for n in NAMES}
        print("  " + "; ".join(f"{n}: {s} snappages={sp}" for n, (s, sp) in results.items()))
        want_snap = mode == "rollback"
        if all(s == 200 and sp == want_snap for s, sp in results.values()):
            print("done: both addresses show the " + ("SnapPages" if want_snap else "new") + " site")
            return
    print("Records are set, but the site didn't confirm within 15 minutes (certificates or caches may still be settling). Check by hand.")
    sys.exit(2)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "check")
