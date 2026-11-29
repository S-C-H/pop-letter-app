# Website upkeep

- Keep this a small, buildless static site with no runtime dependencies, external scripts, fonts, analytics or trackers.
- Keep links and assets relative so routes work at both the project subpath and custom-domain root. Canonical URLs should use `https://pop-letter-app.squared.nz`.
- Keep app behavior and privacy statements grounded in shipped app code. Website hosting may process ordinary request and security information.
- Do not alter the SCOWL license files; preserve their bytes exactly.
- Stage only the allowlisted website files with `python3 scripts/stage_site.py`; publish `dist/` to Cloudflare Pages only after the repository owner configures the project and DNS. Do not merge without Sam's authorization.
