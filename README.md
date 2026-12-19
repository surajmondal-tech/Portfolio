# Suraj Mondal — Portfolio

A single-page portfolio website built with Flask (HTML/CSS/JS), hosted on Vercel.

## Files

```
index.html             # single-page site (all content)
assets/style.css       # styling
assets/script.js       # mobile nav, active links, reveal-on-scroll
assets/Suraj_Mondal_CV.pdf
app.py                 # Flask app (also serves as the deployment entry point)
requirements.txt
```

## Local run

```powershell
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000.

## Deploy (Vercel)

1. Push this folder to a GitHub repository.
2. On vercel.com → **Add New → Project** → import the repo.
3. Framework preset: **Other**. Build command: leave empty. Output directory: leave empty.
4. Deploy. Vercel detects `vercel.json` and serves `index.html` + `assets/` statically.

Vercel serves everything without running Flask, so the site stays fast and free on the Hobby plan.

## Customising

- Personal details: search `index.html` for the emails/phone/LinkedIn/GitHub. The CV currently has no LinkedIn or GitHub URL filled in, so add them before publishing.
- Changes need `assets/Suraj_Mondal_CV.pdf` copied to `assets/` (it already is).
