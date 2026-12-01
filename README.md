# Empiria website

Static site built with [Hugo](https://gohugo.io/) (extended, 0.167 or later). No theme, no Node.

## Run it

    just serve            # builds for localhost and serves http://localhost:8080
    hugo server           # live reload while editing

## Edit it

- Pages are markdown in `content/`. Home page text is in `content/_index.md` front matter.
- People are `content/team/*.md`, talks `content/talks/*.md`, posts `content/writing/*/index.md`, projects `content/projects/*.md`.
- Site settings, menu and contact details are in `hugo.toml`.
- Styles: `assets/css/brand.css` (the Empiria brand file, copied unchanged) and `assets/css/site.css`.

## Checks

    uv run --with playwright python tools/check.py

Builds the site, screenshots every page at 400, 768 and 1280px in light and dark (into `screenshots/`, git-ignored) and reports overflow, console errors, heading counts and broken internal links.

## Deploy

`just deploy` uploads `public/` to Swarm. GitHub Pages builds from `.github/workflows/gh-pages.yml` on pushes to main.
