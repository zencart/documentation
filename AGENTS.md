# AGENTS.md — Zen Cart Documentation

Guidance for AI coding agents (and humans) working in this repository. It is the Hugo + Docsy
source for https://docs.zen-cart.com/. Merges to `master` are deployed to that site by Netlify.

The Zen Cart application itself lives in a separate repository, https://github.com/zencart/zencart.
The docs describe that code, so the code is the source of truth (see "Documenting code behavior").

## Content versus site harness

Documentation data lives under `content/`. Everything else at the root is the build harness.

### `content/` — what gets published

| Directory | Audience and purpose |
|---|---|
| `content/user/` | Store owners and admins: installing, configuring, running and upgrading a store. Published at `/user/`. |
| `content/dev/` | Developers: architecture, plugins, templates, testing, contributing to core. Published at `/dev/`. |
| `content/release/` | Release-specific documents for each Zen Cart version: what's new, changed-file lists, installation and upgrade readmes. Mostly historical publishing; new files are added when a release ships, and older ones are rarely edited. |
| `content/history/` | Archive of older releases and download links. Historical; leave alone unless asked. |
| `content/images/`, `content/css/` | Shared images and page CSS referenced from content. |
| `content/search.md`, `content/_index.html` | Search page and home page. |

Most new or changed documentation belongs in `content/user/` or `content/dev/`. Decide which by
audience: a store owner clicking through the admin is `user`, and someone writing PHP, a plugin or a
template is `dev`. When a topic has both sides, write each page for its own audience and cross-link
them.

### Harness — the site build

- `config.toml`: site configuration, Docsy params, menus.
- `layouts/`: Hugo template overrides and shortcodes (`layouts/shortcodes/`). `layouts/release/`
  and `layouts/codepage/` serve the release notes and code-reference pages.
- `assets/`, `static/`, `i18n/`: SCSS, static files and UI strings.
- `scripts/hugo.js`: wraps Hugo so the native Dart Sass from `sass-embedded` is on PATH.
  `scripts/check-site.py` checks a production build.
- `go.mod`, `go.sum`, `package.json`, `package-lock.json`, `packages/hugoautogen/`: Docsy as a Hugo
  module, plus its npm dependencies. Change these only when upgrading Docsy (see `README.md`).
- `netlify.toml`, `Dockerfile`, `docker-compose.yml`: deployment and the local container. Keep the
  Hugo version in step across these and `README.md`.

Generated or gitignored, never edit: `public/`, `resources/`, `node_modules/`.

## Writing rules

`CONTRIBUTING.md` is the authoritative style guide; read it before adding a page. The rules most
often missed:

- Every page starts with front matter (`title`, `description`, `weight`; `category` where the
  section uses it). Do not add a `#` heading; the `title` is the page heading (an `H1`). If a title
  contains a colon, enclose the title in single quotes.
- `weight: 10` by default, so pages sort alphabetically; `weight: -1` for a section's introductory
  page. Some sections, such as release history, sort differently on purpose.
- Internal links are root-relative paths under `content/`, end with `/`, and omit `.md`:
  `[Encapsulated plugins](/dev/plugins/encapsulated/)`, or with an anchor,
  `/dev/plugins/encapsulated/manifests/#minzcversion`. Link to generated header anchors, not
  hand-made `<div id>` tags.
- When moving or renaming a page, keep the old URL working with an `aliases:` entry in front matter.
- Use the placeholders `YOURSITE`, `YOURTEMPLATE`, `YOURLANGUAGE`, `YOURACCOUNTFOLDER` and
  `YOURSUBFOLDER`, and no other forms.
- Admin click paths use ` > `: `Configuration > EZ-Pages Settings`.
- Put inline code, filenames and constants in backticks.
- Put code blocks in standard markdown blocks beginning with 3 backticks and ending with 3 backticks. The opening 3 backticks should be followed with `php` to denote that the codeblock is PHP code. Other such language indicators include css, html and js.
- Describe current behavior first and history after, if at all. To introduce something new, write
  "Since Zen Cart vX.Y.Z, ..." rather than "In vX and higher".
- One theme per pull request.

## Documenting code behavior

The docs should match what the code does, not what an older page or forum post says.

- Before documenting or correcting a behavior, read the code in a checkout of zencart/zencart, and
  the tests covering it, and describe what you find there. A docblock or a test name is a claim, not
  evidence.
- Say which release introduced the behavior, and what happens on older releases where that matters
  (for example, "older versions ignore this key").
- This branch is published as the current docs site. `plan/docsy-versioning-plan.md` proposes
  per-release branches and a `dev` branch for unreleased features, but those do not exist yet. Until
  they do, document an unreleased feature here only with the "Since Zen Cart vX.Y.Z" phrasing, so a
  reader on a current release knows it does not apply to them.
- When the code and an existing page disagree, fix the page in the same change, or note the
  disagreement in the pull request if fixing it is out of scope.

## Local build and checks

Requirements and setup are in `README.md` (Hugo Extended at the pinned version, Go, Node 24).

```sh
npm ci
npm run hugo -- server          # live preview
npm run build                   # production build into public/
python3 scripts/check-site.py public
```

Always run Hugo through `npm run hugo -- ...`, never a bare `hugo`. 

Pull requests also get a Netlify deploy preview (unless they're submitted as drafts, so avoid doing that if the work is something ready to review); include the preview URLs of changed pages in the PR (see `CONTRIBUTING.md`).
