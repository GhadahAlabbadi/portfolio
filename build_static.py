"""Build the portfolio as a static website in ./dist.

Render (static site) runs:  pip install -r requirements.txt && python build_static.py
and serves the dist folder. A static site never sleeps, so it opens instantly.

Pages are rendered with Django exactly as the live server would render them,
so templates, content.py and the static files stay the single source to edit.
Run it locally too, then open dist/index.html through any static server.
"""
import os
import shutil
import sys
from pathlib import Path

SITE_HOST = os.environ.get("SITE_HOST", "ghadah-portfolio.onrender.com")

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
os.environ["DEBUG"] = "False"  # hashed, cache-safe static file names
os.environ["ALLOWED_HOSTS"] = SITE_HOST
os.environ.setdefault("SECRET_KEY", "static-build-only")

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR))

import django  # noqa: E402

django.setup()

from django.conf import settings  # noqa: E402
from django.core.management import call_command  # noqa: E402
from django.test import Client  # noqa: E402

DIST = BASE_DIR / "dist"

# Each page and the file it is saved as. "/404/" becomes the site's not-found page.
PAGES = {
    "/": "index.html",
    "/emaa-expo/": "emaa-expo/index.html",
    "/404/": "404.html",
}


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()

    # 1. Static files, with content-hashed names (site.3f2a1c.css), into dist/static.
    call_command("collectstatic", interactive=False, verbosity=0)
    shutil.copytree(settings.STATIC_ROOT, DIST / "static")

    # 2. Pages, rendered as if requested at https://SITE_HOST.
    client = Client()
    for url, out in PAGES.items():
        response = client.get(url, secure=True, HTTP_HOST=SITE_HOST)
        expected = 404 if out == "404.html" else 200
        if response.status_code != expected:
            raise SystemExit(f"{url} returned {response.status_code}, expected {expected}")
        target = DIST / out
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(response.content)
        print(f"built {out}")

    print(f"Static site ready in {DIST}")


if __name__ == "__main__":
    main()
