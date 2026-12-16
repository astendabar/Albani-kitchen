# Ketobiotic Kitchen

An installable phone web app (PWA) for our ketobiotic recipe collection: 62
recipes with search and filtering, a shopping-list builder, two pantry lists
(home and summer house), a meal calendar, editable recipe categories, and a "tried it" tracker with notes.

Data is currently saved in each browser only, except recipe photos.

Recipe photos can be taken with the camera or picked from the library. They
are shrunk to at most 1600 px and kept in the browser's IndexedDB. After
signing in with an email code ("Back up photos online" under a recipe's
photos), each photo is also copied to Supabase, and photos missing from a
browser (new phone, cleared history) are downloaded again.

Supabase project `albani-kitchen` (`zkrziqxrlzfeafavvrfc`, Stockholm):
- table `public.photos` (`id`, `user_id`, `recipe_id`, `path`, `created_at`)
- private storage bucket `photos`, files at `<user id>/<recipe id>/<photo id>.jpg`
- row level security: each signed-in account sees and changes only its own
  rows and files.

The URL and publishable key are in `template.html` (`SB_URL`, `SB_KEY`); they
are meant to be public. `public/vendor/supabase.js` is the browser build of
`@supabase/supabase-js` 2.120.1, served locally so it works offline.

## Files

- `recipes-source.json` — the raw recipe data the original 60 recipes were
  scraped from. Read by `build.py`; never edited.
- `build.py` — cleans and annotates the recipe data (categories, Celsius,
  gluten notes), appends the two hand-added recipes, injects the JSON into
  `template.html`, and assembles the deployable site in `dist/`.
- `template.html` — the page: markup, styles and JavaScript, with a
  `/*DATA*/[]` placeholder for the recipe data. Edit this for UI changes.
- `public/` — static files copied into `dist/` as-is: `manifest.webmanifest`,
  `sw.js` (service worker; `__BUILD__` is replaced with a content hash so each
  build gets a fresh cache) and `icons/`.
- `public/vendor/supabase.js` — the Supabase client library (MIT licence in
  `supabase-LICENSE`).
- `make_icons.py` — regenerates `public/icons/` (needs Pillow and macOS's
  Georgia font). Only needed when changing the icon.
- `dist/` — build output, not committed.

## Building and running locally

```
python3 build.py
python3 -m http.server 8765 -d dist
```

Then open http://localhost:8765. The service worker only runs over `http(s)`,
not when opening the file directly.

## Adding a recipe

Append a new entry to the `out` list near the bottom of `build.py`, following
the shape of the two hand-added recipes already there (`id`, `name`, `veg`,
`yield_`, `serving`, `src`, `srcname`, `ing`, `steps`, `cat`, `f`/`c`/`p`
macros, `gl` gluten notes), then rebuild.
