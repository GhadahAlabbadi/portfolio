# Ghadah Alabbadi – Portfolio

My personal portfolio website, built with Django.

- Home page: `/`
- Preview of the "page not found" design: `/404/`

## Project structure

| Path | What it holds |
|---|---|
| `pages/content.py` | All the text on the site, plus the course and certificate links |
| `templates/` | Page layout (`base.html`, `home.html`, `404.html`, and `_sky.html` for the light mode sky) |
| `static/css/site.css` | Design: colours, type, layout and animation, for dark mode and the sunny light mode |
| `static/js/site.js` | Loader, starfield, typing roles, counters, poster lightbox, tabs, copy email, contact form |
| `static/img/` | Project posters and the favicon |
| `static/files/` | Save `Ghadah_Alabbadi_CV.pdf` here to show the Download CV button |

The site has no database. To change any text, edit `pages/content.py`.

The contact form sends messages straight to my email through Web3Forms (the access key is in `pages/content.py`).

## Run it locally (Windows PowerShell)

```powershell
cd C:\Users\ghada\Documents\Portfolio
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py runserver
```

Then open http://127.0.0.1:8000/

If PowerShell blocks the activate script, run this once and try again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Deploy on Render (static site)

The site is published as a Render **static site**, so it never sleeps and opens instantly.
`build_static.py` renders every page with Django into the `dist` folder.

In Render, choose **New > Static Site**, select the repository and set:

- Build command: `pip install -r requirements.txt && python build_static.py`
- Publish directory: `dist`
- Environment variable: `PYTHON_VERSION` = `3.12.7`

Every push to `main` rebuilds the site. Missing pages show `404.html`.

To check the static version locally:

```powershell
python build_static.py
python -m http.server 8080 --directory dist
```

Then open http://127.0.0.1:8080/

## Credits

Fonts from Google Fonts: Bricolage Grotesque, Manrope and JetBrains Mono.
