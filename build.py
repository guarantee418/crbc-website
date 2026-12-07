#!/usr/bin/env python3
"""Renders templates/*.html (Jinja2) into docs/ as static pages for GitHub Pages.

Run `python3 build.py` after editing anything in templates/ or assets/,
then commit the docs/ folder. GitHub Pages (set to serve from main /docs)
picks up the change automatically.
"""
import datetime
import shutil
from pathlib import Path

from jinja2 import Environment, FileSystemLoader

ROOT = Path(__file__).parent
TEMPLATES = ROOT / "templates"
OUT = ROOT / "docs"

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
}


def main():
    env = Environment(loader=FileSystemLoader(str(TEMPLATES)))
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)

    year = datetime.date.today().year
    for name, ctx in PAGES.items():
        template = env.get_template(name)
        html = template.render(year=year, **ctx)
        (OUT / name).write_text(html, encoding="utf-8")
        print(f"built {name}")

    # static assets
    shutil.copytree(ROOT / "assets", OUT / "assets")

    # GitHub Pages: don't run content through Jekyll
    (OUT / ".nojekyll").touch()

    print(f"\nDone. {len(PAGES)} pages in {OUT}/")


if __name__ == "__main__":
    main()
