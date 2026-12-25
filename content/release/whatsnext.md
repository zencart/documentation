---
title: What's Next for Zen Cart? 
description: Upcoming changes to Zen Cart 
category: release
weight: 100
layout: docs
noindex: yes
---

{{% construction %}}

## 3.0.0 

The improvements included and under consideration for inclusion in v3.0.0 are as follows.  The changes which are most notable are bolded.  

**Note: Until the build is released, this list is preliminary and subject to change.**

- **New Enhancement: Admin modernization** as demonstrated in [this PR](https://github.com/zencart/zencart/pull/7458).
- **New Feature: <a href="https://github.com/zencart/zencart/discussions/7570">Encapsulated Templates</a> are supported, so that all template related files can be under a single folder.  A Responsive Classic plugin template is included.** (#7720)
- **New Feature: <a href="https://github.com/zencart/zencart/discussions/6428">Child Templates</a> will be supported, so that storeowners can more easily determine what has been changed from the base release of a template. (Still Tentative)** 
- Modernization: Use of Bootstrap 5 in both the storefront and back end is under consideration. (Still Tentative)
- Modernization: support for older `define` based language files will be dropped.  Moving forward, only [Array based language files](/dev/languages/158_language_files/) will be supported. 
- Modernization: Encapsulated plugins will have the ability to insert template content.
- **New Feature: Command line console (`zc_cli.php`), with built-in commands such as `version:show`, `plugin:list` and `config:get`.  Encapsulated plugins can provide their own commands.** (#7674)
- New Feature: Product reviews may now have an optional title.  The default minimum review length is reduced from 50 characters to 5. (#7459)
- New Feature: Template-related settings in Admin > Configuration can be changed for all templates or for one specific template. (#7935)
- New Feature: Changing a customer or admin password logs out that account's other sessions. (#7833)
- **Modernization: The minimum PHP version is raised to 8.3.** (#7579)
- **Modernization: The admin now shares the storefront's `includes/configure.php`; `admin/includes/configure.php` is no longer needed.  An old admin `configure.php` is still read if present, but should be deleted after upgrading.** (#7773)
- Modernization: `HTTPS_SERVER`, `ENABLE_SSL` and the related admin and catalog constants are removed from `configure.php`.  They are still defined automatically for backward compatibility. (#7772)
- Modernization: Configuration settings are now read using the `zen_config()` function rather than as PHP constants. (#7721)
- Modernization: Email sending has moved to a new `Email` class.  The existing email functions still work. (#7821)
- Modernization: Email templates have a cleaner, updated layout. (#8004)
- Modernization: GZip compression has been removed from Zen Cart, along with its configuration setting; use the [webserver's compression](/user/speed/gzip/) instead. (#7760)
- Modernization: The obsolete New Listing, Featured Listing and All Listing configuration menus are removed. (#7695)
- Admin: Date ranges may be selected on the best customers and products purchased reports. (#7928)
- Admin: The Customers page loads faster, because order statistics are only calculated for the selected customer. (#7946)
- Admin: The Define Pages Editor text area can be expanded. (#7658)
- Admin: The template version is shown in the template selection pulldown. (#7589)
- Admin: Configuration settings with more than two options use a dropdown. (#7698)
- Admin: When two languages are active, the language selector is an icon toggle. (#7670)
- Admin: The option to reset product views has been restored to Store Manager. (#7662)
- Plugins: A plugin's manifest may specify the oldest Zen Cart version it supports, using [`minZcVersion`](/dev/plugins/encapsulated/manifests/#minzcversion). (#8176)
- Plugins: Plugin installers can run their own checks before an install, uninstall, upgrade, enable or disable, and can remove old files and directories.  See [Installer Classes](/dev/plugins/encapsulated/installer_classes/). (#7587, #7576)
- Plugins: Encapsulated plugins may provide `html_includes` (define pages) files. (#7710)
- Core: The email logo's alt text and title text are now separate fields. (#7580)
- Core: Extra language files correctly fall back to the default language. (#7650)
- Storefront: A cache-busting parameter is added to CSS and JavaScript file links, so browsers pick up changed files. (#7596)
- Storefront: Password fields in `responsive_classic` have an icon to show or hide the password. (#7605)
- Storefront: Corrected the display of the state field, and its required symbol, on address forms. (#7681, #7691)
- POSM: POSM-managed products are now being disabled when a product's overall quantity is zero (if so configured).
- Test: Major updates to test framework.

## 2.3.0 
The improvements which will be included in v2.3.0 are as listed in [What's New in 2.3.0  page](/release/whatsnew_2.3.0/).

## 2.2.3
Zen Cart 2.2.3 has been released; changes are now listed in [What's New in 2.2.x](/release/whatsnew_2.2.0).

Initially we thought we would forego the 2.2.3 release in favor of 2.3.0. 
But we decided to do a 2.2.3 release after all to make the security and robustness improvements we've been working on available as soon as possible. 

2.2.3 is a full release for upgraders from 2.1.x or prior releases.  A patch version is also provided as a drop in update to Zen Cart 2.2.2 and 2.2.1.  

The most important changes are also provided as patches for Zen Cart 2.0.1 and 2.1.0.  See the [2.2.3 Release Announcement](https://www.zen-cart.com/threads/207577#post-1348470) for details. 

## 2.2.2
Zen Cart 2.2.2 has been released; changes are now listed in [What's New in 2.2.x](/release/whatsnew_2.2.0).

## 2.2.1 
Zen Cart 2.2.1 has been released; changes are now listed in [What's New in 2.2.x](/release/whatsnew_2.2.0).


