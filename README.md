# Agentic CTF event site

A static site with no build step: plain HTML, `style.css` and `config.js`. It is served by GitHub Pages and can also deploy to Firebase Hosting (`firebase.json`).

- **Change links** (the platform URL, the WhatsApp help group) in `config.js` only.
- **Check before pushing:** `python tools/check_site.py`. It flags broken internal links, a missing `<title>` or viewport, and any `TODO`.
- **Firebase Hosting:** `firebase login`, `firebase use <project>`, then `firebase deploy --only hosting`.
