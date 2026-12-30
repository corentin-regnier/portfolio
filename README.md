# Portfolio

Static portfolio site in French: plain HTML, CSS and a little JavaScript, no framework, no external resource, no tracker.

| Path | Role |
|---|---|
| `site.json` | Contact details and legal notice fields. The only place to change the e-mail address. Set `vat` to `null` to remove the VAT line. `path` is the address of the site on its host, used by the 404 page: `/` with a domain name. |
| `content/*.md` | One file per project. The number sets the order, the first three are featured. `search` is the page title shown by search engines and link previews: plain words a visitor would type, claiming no more than the page does. |
| `public/assets/` | `style.css` (theme), `motion.css` and `app.js` (animations, search, filter, theme switch), icon, photo, diagrams with their animated layer (`*-flux.svg`), thumbnails |
| `tools/build.py` | Builds the pages into `public/` (Python 3.11 or later, standard library only). The HTML files are not committed. |
| `tools/check.py` | Checks links, anchors, alternative texts and external resources |
| `tools/draw.py`, `tools/thumbs.py` | Draw the diagrams and thumbnails (need the Segoe UI and Consolas fonts) |

## Build and preview

```sh
python3 tools/build.py && python3 tools/check.py
python3 -m http.server 8792 --bind 127.0.0.1 --directory public
```

The site stays complete without JavaScript, and all motion stops with the "reduce motion" setting of the system. A content
security policy forbids inline scripts and styles.

After changing a diagram:

```sh
uv run --with resvg-py python tools/draw.py
uv run --with resvg-py python tools/thumbs.py
```

## CI and publishing

`.github/workflows/site.yml` builds and checks the site on each push to `main` and each pull request. It never publishes
by itself: run the workflow by hand on `main` with "publish" ticked. The job stops if a field is still to fill.
GitHub Pages must be set to the "GitHub Actions" source first.

Commit messages follow [Conventional Commits](https://www.conventionalcommits.org), checked by
`.github/workflows/commitlint.yml`. A change of text in `content/` is a `feat`, `fix` or `docs` commit: `content:` is not
an accepted type.
The check downloads commitlint with `pnpm dlx` (pnpm itself is installed with `npm`), in versions pinned in the workflow: no bot updates it and its own
dependencies are not locked. That job has a read-only token and no secret.

### Security updates

The site has no runtime dependency. Dependabot watches the GitHub Actions of the CI, proposes the fix, and
`site.yml` merges it into `main` by itself once the checks pass. Other updates come once a month and wait for a person.

Actions are referenced by exact version, not by SHA, because GitHub raises no alert for a SHA. Only use actions
published by GitHub itself (`actions/*`).

Every figure says what was measured or estimated, on what, and under which conditions: no reading may promise more than
the project did. Projects are described without naming any employer, client or internal product. Keep it that way, including in images
and commit messages.
