#!/usr/bin/env python3
"""Renders templates/*.html (Jinja2) with the content in content/*.yml into docs/.

Cloudflare Pages runs this on every push to main (build command
`pip install -r requirements.txt && python build.py`, output folder `docs`),
so an edit made in Pages CMS goes live by itself in a minute or two.
Run it yourself only to preview locally.
"""
import datetime
import shutil
from pathlib import Path

import markdown as md
import yaml
from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup

ROOT = Path(__file__).parent
TEMPLATES = ROOT / "templates"
OUT = ROOT / "docs"
CONTENT = ROOT / "content"
SITE_URL = "https://calvaryroadbaptistchurch.org"

PAGES = {
    "index.html": {"title": "Home", "active": "home",
                    "description": "Calvary Road Baptist Church in Indian Head, MD. Join us Sundays at 10 AM, 11 AM, and 5 PM, and Wednesdays at 7 PM."},
    "about-us.html": {"title": "About Us", "active": "about",
                        "description": "Our Statement of Faith."},
    "missions.html": {"title": "Missions", "active": "missions",
                        "description": "The missionaries and ministries Calvary Road Baptist Church supports around the world."},
    "ministries.html": {"title": "Ministries", "active": "ministries",
                          "description": "Teens, Sunday School, Bus Ministry, Junior Church, Calvary's Cubs, and Nursery at Calvary Road Baptist Church."},
    "media.html": {"title": "Sermons & Media", "active": "media",
                    "description": "Watch Calvary Road Baptist Church live or catch up on past sermons."},
    "connect.html": {"title": "Connect With Us", "active": "connect",
                       "description": "Get in touch with Calvary Road Baptist Church."},
    "plan-your-visit.html": {"title": "Plan Your Visit", "active": "visit",
                               "description": "Everything you need to know before your first Sunday at Calvary Road Baptist Church."},
    "giving.html": {"title": "Giving", "active": "giving",
                      "description": "Give online to Calvary Road Baptist Church."},
    "teens.html": {"title": "Youth Group", "active": "",
                    "description": "Another Generation, the youth group of Calvary Road Baptist Church."},
}


def load_content():
    return {f.stem: yaml.safe_load(f.read_text(encoding="utf-8")) or {} for f in sorted(CONTENT.glob("*.yml"))}


def tel(phone):
    digits = "".join(c for c in str(phone) if c.isdigit())
    return "+1" + digits if len(digits) == 10 else digits


def main():
    env = Environment(loader=FileSystemLoader(str(TEMPLATES)), autoescape=True)
    env.filters["markdown"] = lambda text: Markup(md.markdown(text or ""))
    env.filters["tel"] = tel
    content = load_content()
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    year = datetime.date.today().year
    for name, ctx in PAGES.items():
        template = env.get_template(name)
        html = template.render(year=year, **content, **ctx)
        (OUT / name).write_text(html, encoding="utf-8")
        print(f"built {name}")

    # static assets
    shutil.copytree(ROOT / "assets", OUT / "assets")

    # Cloudflare Pages extras (_redirects, robots.txt)
    for f in (ROOT / "static").iterdir():
        shutil.copy(f, OUT / f.name)

    # sitemap for search engines
    urls = "".join(
        f"<url><loc>{SITE_URL}/{'' if n == 'index.html' else n[:-5]}</loc></url>" for n in PAGES
    )
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n',
        encoding="utf-8")

    # GitHub Pages preview: don't run content through Jekyll
    (OUT / ".nojekyll").touch()

    print(f"\nDone. {len(PAGES)} pages in {OUT}/")


if __name__ == "__main__":
    main()
