# Notes on the new site

## Stack and why
Plain Hugo with no theme, Tailwind or Node. The existing GitHub Pages and Swarm deploys already use Hugo, content stays markdown and front matter that non-developers can edit, and a build takes well under a second. Fonts are self-hosted (IBM Plex Sans, Plex Mono, Caveat), one fingerprinted stylesheet, about 20 lines of inline JavaScript (theme and menu toggles). Internal links are relative, so it works on eth.limo as well as empiria.co.uk.

## Structure
Home, /software/ (audience A), /teams/ (audience B), /how-we-work/, /team/, /writing/ (post plus talks list), /talks/<slug>/, /projects/, /contact/, 404, sitemap, robots.txt. No Anvil landing page. Contact embeds contact.empiria.co.uk with the theme handshake with a link to open the form on its own page; no email address is shown anywhere on the site (it gets spammed).

## Run
In the worktree: `just serve`, then open http://localhost:8080. Checks: `uv run --with playwright python tools/check.py` (needs HUGO_CACHEDIR to be writable if your home cache is read-only).

## Verified
20 pages (sitemap plus 404) at 400, 768 and 1280px, light and dark: no horizontal overflow, one h1 each, no console errors (apart from external embeds, see below), no broken internal links, 44px targets on mobile. Contrast computed for the token pairs: body text 7.5 or better in both themes, buttons 8.9 or better. Exception: the accent colour on paper3 (footer and call-to-action band) is 4.27 in light, so don't use accent emphasis there.

## Decisions you may want to reverse
- Light by default, dark by toggle only (no OS detection). Dark tokens are my own extension of the brand.
- brand.css is included unchanged, with overrides in site.css (no paragraph drop cap, button colours, ink70 instead of ink40 for secondary text).
- Dropped old content: the 2012 Oracle post, theme-switcher demo, Hugoplate testimonials. Both kept posts live at /writing/<slug>/ and are aliased from every old form (/blog/<file>/, the title-slug URL and their /en/ versions, plus /blog/ and /en/blog/); tools/old_urls.txt lists them and check.py fails if one stops resolving. /en/projects/taco-demo/ (linked from the taco-demo README) still 404s.
- Kept the Anvil post (two time-relative phrases made absolute), the 2018 and 2024 talks, the Taco demo as a project.
- Added the three 2026 Anvil User Group talks (source: vault `projects/empiria/anvil-user-group.md`).
- Projects shown: Anvil Extras and the Taco demo. One work-in-progress project, Iris (unreleased) and Proteus (closed) are left out. That leaves the projects page thin with two entries; more shop-window projects would help.
- "Freelance" removed from the bios; bios rewritten from the old ones.
- No personal email addresses; the named-person route is a line on the contact page asking who you'd like to talk to.
- Videos use youtube-nocookie, so no cookie banner. There is no privacy page.

## For you to supply
- What happens in a first conversation, response time, how engagements are structured or priced (how-we-work is deliberately short).
- Whether personal addresses or a named contact can be public.
- Whether AI-agent examples can be public, and further talks, posts and project descriptions.
- A privacy notice if you want one.
- Whether the Taco demo embed is still live.
- Domain and CNAME settings for GitHub Pages (no CNAME file is in the repo) and the Swarm CI.

## Facts Owen must confirm

## Not checked
- Contact form submission and the Anvil embed's theme handshake (the sandbox proxy blocks anvil.works and YouTube).
- The Taco demo and YouTube embeds as rendered.
- Lighthouse.
- The build under Hugo 0.167 (CI pin); I built with 0.171. `locale` replaces the deprecated `languageCode` key.
- The updated `.radicle/ci.yaml` and GitHub workflow have not been run.

## Sources
Old site content (git history of main), vault: `projects/empiria/anvil-user-group.md`, `projects/empiria/iris/iris.md`, `projects/empiria/proteus/Proteus.md`, `technologies/writing/standards-brief.md`; brand: empiria-brand/brand.css.
