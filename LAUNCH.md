# Launch checklist

Facts below come from the old site's repo (origin/main at 140c57d) and this branch. Nothing was fetched from the live site or GitHub, so the items marked "confirm" need someone with access.

## How the current site is published

- empiria.co.uk is GitHub Pages for `Empiria/empiria.github.io`. `.github/workflows/gh-pages.yml` builds on pushes to `main` (Hugo 0.167.0) and publishes with `actions/deploy-pages`. There is no `gh-pages` branch and no `CNAME` file, so the custom domain is set in the repo's Pages settings (confirm).
- The Swarm copy (empiria.eth.limo and friends) is separate. `.radicle/ci.yaml` and `just deploy` upload `public/` to a Swarm feed. It needs `SWARM_BATCH_ID` and a feed identity, kept outside the repo.
- This branch is 21 commits ahead of `origin/main` and 0 behind, so it fast-forwards with no conflicts. It already contains updated versions of the workflow, `.radicle/ci.yaml`, `justfile` and README. Merging to `main` triggers the Pages deploy.
- DNS should not need to change if the site stays on the same Pages repo (confirm the records at Easyspace still point at GitHub Pages).

## Before merging

1. Blocker: build with Hugo 0.167.0 exactly (the CI pin). The work so far used 0.171, and neither the workflow nor `.radicle/ci.yaml` has been run (NOTES.md).
2. Blocker: decide on a privacy notice. The contact form collects personal data and there is no privacy page. Owen to decide; I would treat it as a launch blocker.
3. Blocker: test the contact form on the real domain after deploy, including the theme handshake (`layouts/_default/baseof.html`). The Anvil app must allow embedding from empiria.co.uk. This cannot be checked locally.
4. Can follow: pricing and engagement shape (how-we-work is deliberately short), a named public contact (the no-email rule stays), the Taco demo link (`https://taco-demo.empiria.co.uk` is a link only), more talks and posts, Lighthouse, the light-mode accent contrast (4.27) noted in NOTES.md.
5. `python tools/check.py` must report 0 problems. It builds the production configuration and checks: robots.txt has no Disallow and lists the sitemap, 404.html exists, no noindex on real pages, no email address or mailto, canonical URLs on the base URL, contact iframe present, every old URL in `tools/old_urls.txt` redirects, plus layout checks at 320 to 1280px in both themes.
6. Review the diff to `.github/workflows/gh-pages.yml` and `.radicle/ci.yaml`. The Radicle deploy step still installs nodejs and npm only to get swarm-cli.

## Merge and deploy (Owen)

7. Open a pull request from this branch into `main` and review it. Check `main` is the Pages default branch and whether branch protection applies (confirm).
8. Merge. Watch the Pages workflow. Confirm the Settings, Pages source is "GitHub Actions" and the custom domain is still empiria.co.uk with Enforce HTTPS on.
9. Check https://empiria.co.uk/: home, a talk page, /writing/, a 404 URL, robots.txt (must say Allow: /), /sitemap.xml, and each old URL in `tools/old_urls.txt`.
10. Submit the form on /contact/ and check the theme follows the toggle.
11. If Swarm should stay current: push to Radicle so CI uploads, then `just verify`. Swarm serves from the root of its host, so the root-relative paths work there, but a path-prefixed gateway URL would not.
12. Follow-up: update any inbound links in other repos (old URLs keep working through aliases; `/en/projects/taco-demo/` does not).

## Owen only

- GitHub: merge, Pages settings (source, custom domain, HTTPS), branch protection.
- Easyspace: confirm the DNS records are unchanged (A or CNAME to GitHub Pages). Change nothing unless the Pages setup changes.
- Swarm: the stamp batch and feed secrets for the Radicle CI.
- Decisions: privacy notice, anything in "For you to supply" in NOTES.md.
