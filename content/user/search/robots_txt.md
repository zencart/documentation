---
title: robots.txt
description: Telling search engines and AI crawlers what they may do on your store
category: search
weight: 10
---

A `robots.txt` file tells crawlers (search engines, AI services, and everything else that walks the web automatically) which parts of your site they may fetch. Every store should have one, and it should be reviewed every time you upgrade.

Zen Cart ships a starting point called `robots_example.txt` in the top folder of the download. **It does nothing until you turn it into a real `robots.txt`.** Neither a new install nor an upgrade creates, replaces or updates `robots.txt` for you. If you have never created one, your store does not have one.

## Why it matters for a store

Without a `robots.txt`, every crawler is free to request every URL it can find, as fast as it likes. On a Zen Cart store that causes three real problems:

- **Server load.** Listing pages are built from parameters that can be combined (sort order, page number, manufacturer filter, alpha filter). Crawled blindly, a few hundred products become many thousands of URLs that all show the same products. A busy crawler working through those can slow the store for real customers or run a hosting account past its limits.
- **Crawlers doing work in your database.** Links containing `action=` (add to cart, buy now, notify) and the cart, login and checkout pages make the store do work and start sessions. A crawler gains nothing from them.
- **AI use of your content.** There are now separate crawlers for AI training, for AI search, and for assistants fetching a page because a person asked. Whether your descriptions and photos may be used to train AI models is a business decision. With no `robots.txt` you have not made it; you have left it to each crawler's defaults.

A well-built `robots.txt` also helps search ranking a little, by keeping search engines from spending their time on duplicate listings instead of your product pages.

## What it cannot do

- **It is a request, not a fence.** Well-behaved crawlers obey it. Badly-behaved ones ignore it. To actually stop a crawler you need to block or rate-limit it at the web server, firewall or CDN. See [Blocking attacks](/user/security/blocking_attacks/) and [Cloudflare](/user/security/cloudflare/).
- **It does not hide anything.** The file is public; anyone can read it at `https://YOURSITE.com/robots.txt`. Never list your admin folder, a backup folder, or anything else private in it. Naming a folder there announces that it exists. (See [Renaming your admin folder](/user/installing/rename_admin/).)
- **It does not protect a test site.** Use password protection instead. See [Ensuring your test site doesn't get out to the world](/user/running/local_testing/#ensuring-your-test-site-doesnt-get-out-to-the-world).
- **It does not remove a page from search results.** A page that crawlers are told not to fetch can still be listed if other sites link to it. Keeping pages out of search results is the job of the `noindex` meta tag, which Zen Cart already adds to account, checkout and similar pages. See [Nofollow links](/user/search/nofollow/) for the `ROBOTS_PAGES_TO_SKIP` setting that controls this.

The two tools work together: `robots.txt` keeps crawlers from spending your server's time, and the `noindex` tag keeps private pages out of search results. Don't try to list every private page in `robots.txt`; a page that can't be fetched never gets its `noindex` tag read.

## Creating your robots.txt

1. Find `robots_example.txt` in the top folder of your Zen Cart files. Use the one from the newest Zen Cart release: the example was completely rewritten in v2.2.3, and the one in older versions contains only a single rule. The current file is always available [on GitHub](https://github.com/zencart/zencart/blob/master/robots_example.txt).
2. Copy it and name the copy `robots.txt` (all lower case). Edit it with a [plain text editor](/user/first_steps/useful_tools/#php-html-and-text-editors), not a word processor.
3. Make the two edits described below (subfolder and sitemap), if they apply to you.
4. Upload it to your **webroot** (`public_html`, `httpdocs` or similar), so that it is reachable at `https://YOURSITE.com/robots.txt`.
5. [Check it](#checking-your-robotstxt).

You do not need to remove the comments. Lines starting with `#` are ignored by crawlers, and they explain what each section does when you come back to the file later.

### It must be in the webroot

Crawlers only ever ask for `/robots.txt` at the very top of a hostname. This catches people out in three ways:

- If your store is in a [subfolder](/user/installing/subfolder/) such as `/shop`, the file still goes in the webroot, not in `/shop`. A `robots.txt` inside the store folder is never read.
- Each hostname has its own file. A store at `shop.example.com` needs its own `robots.txt` in the folder that subdomain is served from; the one at `www.example.com` does not cover it.
- If the webroot already has a `robots.txt` (for a blog or an existing website, as in [deployment models 2 and 3](/user/first_steps/deployment_configurations/)), don't overwrite it. Merge the Zen Cart rules into the existing file.

### If your store is in a subfolder

Several rules in the example name `/index.php` directly, for example:

```
Disallow: /index.php?main_page=shopping_cart
```

Those rules only match a store at the top of the site. If your store's address is `example.com/shop/`, they match nothing and silently do nothing. Add your folder to each of them:

```
Disallow: /shop/index.php?main_page=shopping_cart
```

The rules that start with `/*` (such as `Disallow: /*sort=`) need no change.

### Add your sitemap

At the bottom of the example is a commented-out `Sitemap:` line. If you have an [XML site map](/user/search/xml_site_map/), remove the `#` and put in your own full URL:

```
Sitemap: https://www.example.com/sitemap.xml
```

This is the most useful single line you can add. The example slows down many crawlers and keeps them out of duplicate listings; a sitemap hands them a direct list of your product pages instead.

## What the example does if you change nothing else

Renaming the file and uploading it is a supported way to use it. With the defaults:

| Who | What happens |
|---|---|
| Search engines (Google, Bing, Apple, DuckDuckGo, Yandex) | Crawl at full speed. Only duplicate and cart/checkout URLs are trimmed. Your rankings are not affected. |
| AI search and answer engines | Allowed, but slowed down. These can cite and link to your store. |
| AI assistants fetching a page for a person | Allowed, not slowed. Kept out of cart, checkout, login and account pages. |
| AI training and dataset crawlers | Refused. |
| Any crawler not named | Allowed, slowed down, with the same URLs trimmed. |

Refusing AI training does not remove you from search results or from AI answers. Each vendor uses a different crawler name for training than for search, and the example treats them separately.

The comments in the file explain each section, including when a store that writes its own product descriptions might prefer to *allow* AI training. Read the top of the file and Section 5 before you decide.

## Changing the rules safely

A few things about how `robots.txt` works cause most of the mistakes:

- **A crawler obeys only one group**, the one that names it most specifically. Rules under `User-agent: *` are ignored by any crawler that has its own group. If you add a rule that should apply to everyone, add it to every group.
- **Keep the `User-agent:` lines of a group together.** A group ends at its first rule. If you insert a `Disallow:` in the middle of a list of `User-agent:` lines, every crawler below it ends up in a group with no rules, which means "allow everything".
- **`Disallow: /*xyz=` matches text, not a parameter.** Every Zen Cart URL contains `main_page=`, so a rule of `Disallow: /*page=` blocks **your entire site**. This is why the example writes its pagination rule as `/*&page=`. Test any rule you add against an ordinary product URL.
- **`Crawl-delay` is not honoured by everyone.** Google ignores it, and Search Console no longer has a crawl-rate setting. Googlebot slows down by itself when your server answers slowly or returns `503` or `429` responses. Bing and several AI crawlers do honour `Crawl-delay`.
- **Don't block your images, CSS or JavaScript.** Search engines need them to see your pages the way customers do, and product photos bring in image-search traffic.
- **Plugins that add pages or change URLs.** If a plugin gives the cart, login, checkout or search pages different addresses, or adds new sorting or filtering parameters, add matching rules. Plugin pages that should stay out of search results also belong in `ROBOTS_PAGES_TO_SKIP`.

## Checking your robots.txt

- Open `https://YOURSITE.com/robots.txt` in a browser. You should see your file as plain text. If you see a "not found" page or your store's home page, the file is in the wrong folder or has the wrong name.
- Check each address your site answers on (`www` and non-`www`, and any subdomain).
- Use the robots.txt report in Google Search Console and the robots.txt tester in Bing Webmaster Tools. Both show the file as the search engine fetched it and flag lines they could not understand.
- Test a few real URLs from your store: a product page and a category page should be allowed; an add-to-cart link and a sorted listing should be blocked.
- Give it a few days and watch your server's access logs or your host's traffic statistics. See [Traffic](/user/running/traffic/).

Crawlers keep a copy of `robots.txt` and re-read it about once a day, so changes are not instant.

## Keeping it current

- **When you upgrade Zen Cart**, compare your `robots.txt` with the new release's `robots_example.txt` and carry over what has changed. The upgrade will not do this for you.
- **When you move the store** (to or from a subfolder, to a new domain, or from `http` to `https`), fix the `/index.php` rules and the `Sitemap:` line.
- **When you install a plugin** that adds pages, filters or a sitemap.
- **A couple of times a year regardless.** New AI crawlers appear constantly. The example file links to a community-maintained list of them.

If the server returns a server error (a `5xx` status) when `robots.txt` is requested, crawlers are expected to treat the whole site as off limits until it works again. A missing file means the opposite: everything may be crawled. So does any other "not available" response, such as `403 Forbidden` from a host that blocks `.txt` files, so your rules are ignored as if the file weren't there. After any server or hosting change, confirm that the file still loads.
