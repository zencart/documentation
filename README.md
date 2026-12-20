# Zen Cart Developer Docs

[![Netlify Status](https://api.netlify.com/api/v1/badges/4d957b89-ea0c-46dc-93a2-2204d5a1a2b9/deploy-status)](https://app.netlify.com/sites/zencartdocs/deploys)

Merged content changes are deployed automatically to [docs.zen-cart.com](https://docs.zen-cart.com/).

## Contributing

See [CONTRIBUTING](CONTRIBUTING.md) for content structure and contribution guidance. Developer and Storeowner documentation live in `content/dev` and `content/user` respectively.

## Local development

The site uses [Docsy 0.18.1](https://www.docsy.dev/docs/) as a Hugo module. Install Git, Go 1.19 or newer, Node.js 24 with npm, and **Hugo Extended 0.166.0**. The extended edition is required for the site's SCSS. Download a matching Hugo release from [Hugo's releases](https://github.com/gohugoio/hugo/releases/tag/v0.166.0), put `hugo` on your PATH, and check `hugo version` for `extended`. (Newer Homebrew versions of Hugo are not the version used by Netlify.)

Clone your fork, then install the locked frontend dependencies and start the server:

```sh
git clone git@github.com:YOUR-GITHUB-USERNAME/documentation.git zendocs
cd zendocs
npm ci
npm run hugo -- server
```

Open the local URL printed by Hugo. Go downloads the Docsy module automatically; a Git submodule update is not needed. Always run Hugo through the npm script (`npm run hugo -- …`): `scripts/hugo.js` puts the native Dart Sass executable from `sass-embedded` first on PATH. A bare `hugo` command, or the `node_modules/.bin/sass` link (which npm may point at the pure-JS `sass` package), cannot compile the site's SCSS. To reproduce the Netlify production build and check representative outputs:

```sh
npm run build
python3 scripts/check-site.py public
```

The production command writes to `public/` and uses the canonical `https://docs.zen-cart.com/` base URL, as does Netlify. Review `/llms.txt`, a section such as `/dev/index.md`, and a page such as `/dev/testing/index.md` in the output. HTML pages advertise their Markdown alternatives and the site index in the HTML head. Section indexes link to their children. The home page and standalone legacy release HTML files do not have Markdown alternatives. Markdown can retain HTML from source content, and internal links can point to HTML pages. Docsy describes agent outputs as experimental; review them when upgrading.

The testing guide's Markdown tab renderers extract the source between `{{% tab header="..." %}}` and `{{% /tab %}}` to preserve version-specific text and code. If that syntax changes, update the renderers and the output checks together. HTML versions use Docsy's tab shortcodes.

When upgrading Docsy, update the Go module, run `hugo mod npm pack`, refresh `package-lock.json` with `npm install`, and commit the generated `packages/hugoautogen` metadata with the lockfile. Keep the Hugo Extended version in `netlify.toml`, `Dockerfile`, and these instructions aligned. Netlify installs the npm dependencies and runs `npm run build`; Algolia continues to crawl the published HTML on its existing schedule.

### Docker

With Docker and the Compose plugin installed, run `docker compose up --build` and visit `http://localhost:1313`. The image includes Hugo Extended, Go, Node, and npm. The repository is mounted into the container for live editing.

### Security

If you discover any security related issues, please email `security AT zen-cart.com` instead of using the issue tracker.

## License

The MIT License (MIT). Please see [License File](LICENSE.md) for more information.
