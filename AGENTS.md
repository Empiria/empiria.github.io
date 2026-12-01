# AGENTS.md

Guidance for AI assistants working in this repository. Setup, structure and deployment are in [README.md](README.md); decisions and open questions are in [NOTES.md](NOTES.md).

## Site

Plain Hugo, no theme and no Node. Content is markdown in `content/`, templates are in `layouts/`, styles in `assets/css/` (`brand.css` is the Empiria brand file, copied unchanged; put changes in `site.css`). Follow the existing patterns and read a file before editing it.

Check changes with `uv run --with playwright python tools/check.py`.

## Comments

Add comments only where the intention isn't clear from the code or where an obvious alternative doesn't work. Prefer good names and small named functions.

## Radicle

Radicle is used for decentralised collaboration on this repository. DID: `z6MkpNz1akJaoWC26SByZx9BSP5USNQpTsJeeh2ioYmdkBu5`.

Use these exact commands for issues:

```bash
rad issue open --title "Title" --description "Description" --label "priority:high"
rad issue comment <issue-id> --message "Comment text" --no-announce
rad issue state <issue-id> --closed --no-announce   # not "rad issue close"
rad issue assign --add $(rad self --did) --no-announce <issue-id>
rad issue assign --delete $(rad self --did) --no-announce <issue-id>
rad issue label --add "status:in-progress" --no-announce <issue-id>
rad issue label --delete "status:in-progress" --no-announce <issue-id>
```

Always pass `--no-announce` for local-only operations.
