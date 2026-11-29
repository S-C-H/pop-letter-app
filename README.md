# Pop Letter

Official static support, how-to-play, acknowledgements and privacy website for Pop Letter.

## Preview locally

From this directory, run:

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000/>. Stop the server with Ctrl+C.

## Cloudflare Pages hosting

The live site is hosted on Cloudflare Pages at <https://pop-letter-app.squared.nz> and <https://pop-letter-app.pages.dev>. The production branch is `feat/cloudflare-pages`; releases are uploaded directly, and there are no automatic Git deployments. The custom domain uses the Pages project `pop-letter-app`.

The site has no build dependencies or runtime services. To prepare the sanitized upload directory, run from the repository root:

```sh
python3 scripts/stage_site.py
```

This uses only Python's standard library and creates `dist/` with exactly nine public files: the five HTML routes, `styles.css` and three `licenses/` files. `dist/` is ignored by Git. For a local Wrangler direct upload, run:

```sh
wrangler pages deploy dist --project-name pop-letter-app --branch feat/cloudflare-pages
```

Wrangler must already be available locally; do not install it globally. Supply Cloudflare credentials only through the secure environment (for example, `CLOUDFLARE_API_TOKEN`), never as command-line arguments, in this repository, or in the public site. The staging allowlist excludes scripts, credentials, ignored files and other repository content. Do not publish the repository root.

Existing native app builds still link to the original support site, which remains available for those builds. The App Store support, marketing and privacy URLs now use the custom domain. Superseded GitHub Pages hosting is disabled; this repository remains the source.

## Content upkeep

Edit the static HTML and CSS directly. Keep page and asset links relative so they work from the project subpath and custom-domain root. Keep canonical URLs on the custom domain, keep the SCOWL notice files byte-for-byte unchanged, and verify routes in a local preview. See [AGENTS.md](AGENTS.md) for upkeep boundaries.
