# Pop Letter

Official static support, how-to-play, acknowledgements and privacy website for Pop Letter.

## Preview locally

From this directory, run:

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000/>. Stop the server with Ctrl+C.

## GitHub Pages publishing

Publish the root of the `feat/github-pages` branch as the GitHub Pages source. The deployable site is buildless; no package installation or build step is needed. Keep `.nojekyll` and `CNAME` in the published root.

The custom domain is `pop-letter-app.squared.nz`. Its DNS-only CNAME record should point `pop-letter-app` to `s-c-h.github.io`; no proxy is needed. After Pages confirms the domain and its HTTPS certificate is ready, validate the site over HTTPS and enable **Enforce HTTPS** in the Pages settings.

**Domain migration status: pending root activation.** The CNAME file is prepared, but the root owner must configure Pages and confirm DNS/HTTPS before the custom domain is active. Existing native app builds still link to the old support site; those links need a later app build. The root owner will update the Apple listing separately.

## Content upkeep

Edit the static HTML and CSS directly. Keep page and asset links relative so they work both at the GitHub Pages `/pop-letter-app/` subpath and at the custom-domain root. Update canonical URLs for the custom domain, keep the SCOWL notice files byte-for-byte unchanged, and verify every route in a local preview before publishing. See [AGENTS.md](AGENTS.md) for upkeep boundaries.
