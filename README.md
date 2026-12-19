# PARACENT Education website

Static multi-page site. Netlify publishes the `site/` folder (see `netlify.toml`); there is no build step on Netlify.

## Editing

- **Phone, WhatsApp, email, address, site URL:** edit `src/site.json`, then run `python3 build.py`.
- **Page text:** edit the files in `src/pages/`, then run `python3 build.py`.
- **Solutions, FAQ, steps, form options:** edit the lists at the top of `build.py`, then run `python3 build.py`.
- **Design and behaviour:** edit `site/assets/site.css` and `site/assets/site.js` directly (they are not generated).

Commit both `src/` and the regenerated `site/` folder.

## Before going live

- Replace the placeholder contact details in `src/site.json`.
- The founder / proof section on the home page is hidden until real content is ready (search `OWNER` in `src/pages/index.html`).
- In Netlify: enable form detection, add an email notification for the `callback` form.
