# Website upkeep

- Keep this a small, buildless static site with no runtime dependencies, external scripts, fonts, analytics or trackers.
- Keep links and assets relative so routes work at both the project subpath and custom-domain root. Canonical URLs should use `https://pop-letter-app.squared.nz`.
- Keep app behavior and privacy statements grounded in shipped app code. Website hosting may process ordinary request and security information.
- Do not alter the SCOWL license files; preserve their bytes exactly.
- The live site is `https://pop-letter-app.squared.nz` and `https://pop-letter-app.pages.dev`. Cloudflare Pages production uses branch `feat/cloudflare-pages` and direct uploads; there are no automatic Git deployments.
- Stage only the nine allowlisted public files with `python3 scripts/stage_site.py`. To deploy locally with Wrangler, use `wrangler pages deploy dist --project-name pop-letter-app --branch feat/cloudflare-pages`; Wrangler must already be available locally (do not install it globally). Supply credentials only through a secure environment, never command-line arguments or repository files.
- Existing native app builds still link to the original support site, which remains available. The App Store support, marketing and privacy URLs now use the custom domain. Superseded GitHub Pages hosting is disabled; this repository remains the source. Do not merge without Sam's authorization.
