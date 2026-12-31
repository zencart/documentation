---
title: What's New in Version 2.3.x
description: Features and fixes in Zen Cart 2.3.x
category: release
weight: 100
layout: docs
noindex: yes
---

### Zen Cart 2.3.0 is :stop_sign: <font color="red">NOT RELEASED YET</font> :stop_sign:  

{{% release_welcome %}}


About PHP versions
==================

Zen Cart v2.3.x is designed for PHP 8.2 to 8.6, with MySQL 5.7.8+ (or MariaDB 10.2.7+) and Apache 2.2/2.4.

Zen Cart v3.0.0 will require PHP 8.3 or higher, so stores running PHP 8.2 should plan to upgrade PHP before moving to v3.0.0. See the [server requirements](/user/first_steps/server_requirements/) for details.

Upgrade Instructions
====================

See the [online docs](/user/upgrading/) for upgrading advice, including Release-Specific considerations to note regarding this version. 
  
This document only mentions the actual changes specific to v2.3.x since v2.2.4.

All Versions
------------

If you are upgrading from the prior release, please do a [standard site upgrade](https://docs.zen-cart.com/user/upgrading/detailed_upgrading/).

If you are upgrading from a release which is older than the prior release, you may wish to consider starting again using a [database only upgrade](https://docs.zen-cart.com/user/upgrading/db_only_upgrade/).

Many older templates are going to be difficult to bring forward. If you are using an older template - especially one that is not [responsive](https://docs.zen-cart.com/user/template/responsive/) - you may wish to update your template too. See the section below called [Upgrading to a Responsive Template](/release/whatsnew_2.3.0/#upgrading-to-a-responsive-template). 

Be sure to review all the links in this article, including tips on staging the upgrade in a separate directory/folder.

If you are using Addons/Plugins that use modified versions of core Zen Cart files, you must compare those plugin files to the original Zen Cart files of the version for which those plugins were built, to identify the modifications. Subsequently you must replicate those modifications in the release version of the file. Be sure to check the plugin's support thread to see if a new version has been released since the one you installed before.

Always review the [Release Specific Upgrade Considerations](https://docs.zen-cart.com/user/upgrading/release_specific_upgrade_considerations/) for the release you are upgrading to all the way back to the release you are upgrading from.

CHANGELOG - List of Changed Files
=================================

For a list of files that have been changed since v2.2.4, see the [changed_files-v2.3.x](/release/changed_files-v2-3-0/) document.

Upgrading to a Responsive Template
==================================

If your site doesn't look good on a mobile phone or a tablet, it's likely because it's using an older non-responsive template. You can read about [Responsive Templates](https://docs.zen-cart.com/user/template/responsive/) on the help site to learn more.

If you are upgrading an older site, we recommend that you use a responsive template (rather than `template_default` or any older non-responsive template) as the starting point for your upgraded site. Both the [Responsive Classic](https://docs.zen-cart.com/user/template/responsive_classic/) and [Bootstrap](https://docs.zen-cart.com/user/template/bootstrap/) templates are good candidates.  And if you like Responsive Classic, be sure to look at the [Responsive Classic Redesign](https://docs.zen-cart.com/user/template/responsive_classic_redesign/).

Upgrader Notes About Changes to `template_default`
=================================================

Upgraders should make sure they update *BOTH* `template_default` *AND* their custom templates as described here

In Zen Cart the `template_default` directory contains the master copy of all storefront page templates.

The normal procedure for customizing template files for use in your own personalized template is to make a copy of the corresponding file from `template_default`, put it into your own template folder (and matching folder structure), and make your customizations in that copy of the file.

This way the only files you need in your personalized template folder are those that you have altered in some way from `template_default`.

With that explained, it is important that whenever you upgrade your site, you should also inspect ALL the `template_default` files to determine which changes in those files need to be replicated in your customized files. Comparison/Merging Tools are essential for this process; see the [Zen Cart Developer Tools](https://docs.zen-cart.com/user/first_steps/useful_tools/) for recommendations.

The process is simple: compare the `template_default` directory files from your *old* version to the `template_default` files in the *new* version, and replicate any differences in the files in your custom/personalized template in your store. If you based your template on `responsive_classic`, you should also compare and merge any changes from that template.

Then, and only after you have done all those comparisons and updated your customized files in your custom template folder, you will copy the `template_default` files from the new version into the `template_default` directory of your store.

This way you will be left with updated personalized files *and* updated `template_default` files.

Language Files in Zen Cart 1.5.8 and above
==========================================

Upgraders from prior versions of Zen Cart will notice a signficant change to the language files in this version. Because of new stricter PHP standards, simply doing a `define` on language file constants (with multiple `define` operations being done when overrides were present) was not an approach that could be used.

Zen Cart now uses [Array based language files](/user/localization/158_language_files/). For plugins with language files which are not overridden, the older style may still be used.

If you're doing an upgrade from a pre-1.5.8 Zen Cart version and are worried about all the language file changes you'll have to figure out, there is another option. Rather than porting *all* your customizations, you may want to start small and add customizations as they are needed. Many older templates made unnecessary changes which you will not want to carry forward. See [basic language file customizations](https://docs.zen-cart.com/user/localization/basic_158_language_customizations/) for a minimal starting list.

For developers with language skills who would like to build a new translation, [developer information on Array based language files](/dev/languages/158_language_files/) is provided.

Language Files changes in this Release
======================================
If you are a language file developer trying to figure out what changes need to be made to your language pack for this release, [search for the "Language file change" label in Github.com](https://github.com/zencart/zencart/pulls?q=is%3Apr+state%3Amerged+base%3A2.3+label%3A%22Language+file+change%22).

## 2.3.0

**Please note: 2.3.0 has not been released yet**

**Please note: many fixes which were initially targeted for 2.3.0 were backported to 2.2.3 and 2.2.4.  If you are upgrading from 2.2.3 or lower, please see the what's new entries for [2.2.4](/release/whatsnew_2.2.0/#224) and [2.2.3](/release/whatsnew_2.2.0/#223).**

- Admin - Configuration settings whose value is whitespace-only are no longer re-saved on every submit; the form's hidden `original` field now matches its input exactly (#7956)
- Admin - HTML tags in configuration setting titles are rendered again on the Configuration pages, instead of being displayed as text (#7912)
- Admin - Plugin Manager shows an "upgrade available" icon when a newer version of an installed plugin exists (#7908)
- Admin - Retired payment/shipping/order total modules are shown with a gray icon in the Modules list (#8055)
- Admin - New observers allow plugins to add columns to the admin order listing (#8046)
- Admin - Order details page warns when an order's status disagrees with its most recent status history entry (or has no history at all); status history is now ordered reliably when entries share a timestamp (#8070)
- Admin - Customer lifetime value and last-order total are now correct on multi-currency stores (#7947)
- Admin - Store Manager has a new Clear Sidebox Caches option for the categories and manufacturers sideboxes (#8013)
- Admin - Sales Report with Graphs: the daily view no longer shows an eighth day, and the Previous/Next links step correctly, when the week contains a clock change (#8291)
- Admin - Menus listed in `MENU_CATEGORIES_TO_SORT_BY_NAME` no longer show pages for disabled modules, and spaces after commas in that setting are now ignored (#8298)
- Admin - Define Pages Editor opens files which start with `<?php` as plain text, so that a rich text editor cannot damage the PHP (#8279)
- Admin - Configuration settings labeled "PA-DSS" are now labeled "PCI-DSS"; the configuration keys are unchanged (#8258)
- Core - Stray output, such as error messages, is trapped so that it no longer corrupts Ajax responses (#7925)
- Core - `zen_db_perform()` now writes PHP null values as `NULL`
- Core - `dbRepositories` classes hardened: database updates are only allowed from the admin, and field lengths are verified to prevent "data too long" MySQL errors (#8042)
- Core - Fixed PHP error in PayPal admin notification when `ebay_address_id` is missing (#8054)
- Core - PayPal IPN handler copes better with unrelated or incomplete notices (#7918)
- Core - A session whose language has been deleted from the store is reset to an installed language, so category and product names are no longer blank (#8277)
- Security - Create-account field lengths are now validated server-side, preventing accounts being created without an address when over-long values are posted (#7991)
- Search - Fixed MySQL error when sorting search results by date added (or by model when the model column is not displayed) (#7959)
- Storefront - Fixed "Undefined array key suburb" warning on create account (#8048)
- Storefront - Malformed category and product `cPath` values are permanently redirected to the correct path (#7943)
- Storefront - Categories and manufacturers sideboxes run far fewer database queries (#8013)
- Storefront - Gift certificate send page handles customers who have no gift certificate balance (#8239)
- Storefront - Shipping estimator uses the customer's default address when the selected address has been deleted from the address book (#8247)
- Storefront - Accessibility: added a main landmark to the `responsive_classic` and `template_default` page layouts, and more space around the forgot password link on the `responsive_classic` login page. Templates with their own `common/tpl_main_page.php` need the landmark added (#8280)
- Storefront - The default accessibility page text no longer claims the site is accessible to everyone; it now links to Contact Us and shows the customer service telephone number if one is set (#8279)

---

{{% release_footer %}}
