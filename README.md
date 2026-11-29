# Pop Letter

Official static support, how-to-play, acknowledgements and privacy website for Pop Letter.

## Preview locally

From this directory, run:

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000/>. Stop the server with Ctrl+C.

## Cloudflare Pages hosting

The intended host is Cloudflare Pages Free for the public repository [`S-C-H/pop-letter-app`](https://github.com/S-C-H/pop-letter-app), using the `feat/cloudflare-pages` branch. The custom domain is `pop-letter-app.squared.nz`. Hosting activation is pending the repository owner completing Cloudflare project and DNS setup; this repository does not establish a live deployment or automatic deployments.

The site has no build dependencies or runtime services. To prepare a sanitized upload directory, run from the repository root:

```sh
python3 scripts/stage_site.py
```

This uses only Python's standard library and creates `dist/` with the five HTML routes, `styles.css` and `licenses/` files. `dist/` is ignored by Git. Upload only that directory for a dashboard/direct upload. If Cloudflare Git integration is available, configure it to run the staging command and publish `dist/`; that integration and its automatic deployments have not been confirmed. Do not install global deployment tools or publish the repository root: it contains documentation and the staging helper, not just website files. The staging allowlist excludes scripts, credentials, ignored files and other repository content.

Cloudflare setup requires a scoped token with Cloudflare Pages Edit at the account level, plus DNS Edit and Zone Read for `squared.nz`. Do not put token values in this repository or the public site.

**Domain migration status: pending root activation.** The repository owner must create/configure the Pages project, set up DNS and confirm HTTPS before the custom domain is active. Existing native app builds still link to the old support site; those links need a later app build. The old support site remains in place, and the root owner will update the Apple listing separately.

## Content upkeep

Edit the static HTML and CSS directly. Keep page and asset links relative so they work from the project subpath and custom-domain root. Keep canonical URLs on the custom domain, keep the SCOWL notice files byte-for-byte unchanged, and verify routes in a local preview. See [AGENTS.md](AGENTS.md) for upkeep boundaries.
