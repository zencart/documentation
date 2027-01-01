---
title: What's New in Version 2.2.x
description: Features and fixes in Zen Cart 2.2.x
category: release
weight: 100
layout: docs
noindex: yes
---

{{% release_welcome %}}

About PHP versions
==================

Zen Cart v2.2.2 is designed for PHP 8.2 to 8.5 with MySQL 5.7.8+ (or MariaDB 10.2.7+) and Apache 2.2/2.4.

Zen Cart v2.2.3 adds PHP 8.6 support. 

Upgrade Instructions
====================

See the [online docs](/user/upgrading/) for upgrading advice, including Release-Specific considerations to note regarding this version. 
  
This document only mentions the actual changes specific to v2.2.x since v2.1.0.

All Versions
------------

If you are upgrading from the prior release, please do a [standard site upgrade](https://docs.zen-cart.com/user/upgrading/detailed_upgrading/).

If you are upgrading from a release which is older than the prior release, you may wish to consider starting again using a [database only upgrade](https://docs.zen-cart.com/user/upgrading/db_only_upgrade/).

Many older templates are going to be difficult to bring forward. If you are using an older template - especially one that is not [responsive](https://docs.zen-cart.com/user/template/responsive/) - you may wish to consider migrating to [Responsive Classic](https://docs.zen-cart.com/user/template/responsive_classic/) or [Bootstrap](https://docs.zen-cart.com/user/template/bootstrap/).

Be sure to review all the links in this article, including tips on staging the upgrade in a separate directory/folder.

If you are using Addons/Plugins that use modified versions of core Zen Cart files, you must compare those plugin files to the original Zen Cart files of the version for which those plugins were built, to identify the modifications. Subsequently you must replicate those modifications in the release version of the file. Be sure to check the plugin's support thread to see if a new version has been released since the one you installed before.

Always review the [Release Specific Upgrade Considerations](https://docs.zen-cart.com/user/upgrading/release_specific_upgrade_considerations/) for the release you are upgrading to all the way back to the release you are upgrading from.

CHANGELOG - List of Changed Files
=================================

For a list of files that have been changed since v2.1.0, see the [changed_files-v2.2.x](/release/changed_files-v2-2-0/) document.

Upgrading to a Responsive Template
==================================

If your site doesn't look good on a mobile phone or a tablet, it's likely because it's using an older non-responsive template. You can read about [Responsive Templates](https://docs.zen-cart.com/user/template/responsive/) on the help site to learn more.

If you are upgrading an older site, we recommend that you use a responsive template (rather than `template_default` or any older non-responsive template) as the starting point for your upgraded site. Both the [Responsive Classic](https://docs.zen-cart.com/user/template/responsive_classic/) and [Bootstrap](https://docs.zen-cart.com/user/template/bootstrap/) templates are good candidates.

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

## 2.2.4
**Please note: 2.2.4 has not been released yet**

v2.2.4 is a small release intended to fix issues which were discovered in 2.2.3.  
The improvements in v2.2.4 include the following:
- Admin: Fixed - Missing links and PHP deprecation notices on the `stats_customers` and `stats_customers_referrals` pages for superusers.
- Admin: Fixed - PHP warnings on the coupon redemption reports when a customer who redeemed a coupon no longer exists.
- Admin: Fixed - Copy product caused whitescreen. 
- Core: Fixed - "Undefined property" warning during Ajax checkout when a payment module does not declare `collectsCardDataOnsite`.
- Core: PHPMailer updated to 7.5.3.
- **Installer: Fixed - The database upgrade page in `zc_install` could hang in 2.2.3.**
- Installer: Permit `zc_install` to run under PHP 8.6. 
- Installer: Fixed - `REPLACE INTO` statements in upgrade scripts failed with a "table does not exist" error when the store uses a database table prefix.
- Storefront: Fix Specials link in Categories sidebox.
- Storefront: Fixed - Missing payment method title on the Responsive Classic AJAX checkout confirmation page when no payment module is used (e.g. order fully covered by a gift certificate).

## 2.2.3
The improvements in v2.2.3 include the following.  The changes which are most notable are bolded.

**v2.2.3 contains important security fixes.  All stores should upgrade as soon as possible.**

The fixes include two publicly documented SQL injection vulnerabilities.  Public exploits have been reported for both:

- [CVE-2026-108826](https://www.cve.org/CVERecord?id=CVE-2026-108826): PayPal IPN handling.  No login is required.
- [CVE-2026-108829](https://www.cve.org/CVERecord?id=CVE-2026-108829): the admin Modules pages.  An admin login is required.

Upgrading from 2.2.2 to 2.2.3 is very easy; just have your agent apply the `2.2.3-from-2.2.2.patch` file.  See the [installation instructions](https://www.zen-cart.com/threads/207577) for details.

Stores on 2.1.0 or 2.0.x that cannot move to 2.2.3 should install [2.1.1](https://github.com/zencart/zencart/releases/tag/v2.1.1) or [2.0.2](https://github.com/zencart/zencart/releases/tag/v2.0.2).  Have your agent apply the release-appropriate patch file. See the [installation instructions](https://www.zen-cart.com/threads/207577) for details. 

Delete the `zc_install` folder after installing or upgrading.

Cloudflare users please note: Setting [TRUSTED_PROXIES for Cloudflare](/user/security/moving_to_cloudflare/#74-zen-cart-builds-with-trusted_proxies) is discussed in the Cloudflare documentation.

- **Admin: The Admins, Admin Profiles, Install SQL Patches, Define Pages Editor and Display Logs pages are now restricted to superusers.**  They can no longer be granted to a non-superuser profile, and are hidden from non-superuser menus.  Review your admin profiles after upgrading.
- Admin: Admin login lockout handling corrected: the lockout limit is returned to 6 attempts, expired lockouts now reset properly, and lockout messages show the actual limit and timer values.
- Admin: Throttling added to the admin MFA page.
- Admin: Fixed - Infinite loop on the MFA screen for non-superusers.
- Admin: The admin dashboard and setup wizard now refuse visitors who are not logged in.
- Admin: Admin notices are only shown to authorized admin users.
- Admin: A warning is shown if the `zc_install` folder is still present, including when it has been renamed.
- Admin: A warning is shown if the store appears to be behind a proxy but `TRUSTED_PROXIES` is not set.
- Admin: Fixed - Configuration settings were oversanitized when saved.
- Admin: Coupon minimum/maximum values are clamped to guard against data entry errors.
- Admin: When copying a product, additional images tracked in the database can now be associated with the new product.
- Admin: Order comments submitted via Admin > Orders are sanitized.
- Admin: Customer statistics reports only link to customer and order details when the admin's profile allows access to those pages.
- Admin: Images are only deleted when they are inside the images directory; image folders which are symbolic links are supported.
- Admin: Improved output escaping on a number of admin pages, including Customers, Featured Products, Featured Categories, Specials, Banners, Zones, Gift Vouchers, Developers Tool Kit, Install SQL Patches, System Inspection and Who's Online.
- Admin: Improved handling of module setting values, copied product attributes and product notification selections.
- Admin: Gift voucher mail and send pages repeat their checks when processing.
- Admin: Plugin Manager hardened against tampered requests.
- Admin: The Plugin Manager update check compares version numbers numerically, so `v1.0.1` and `1.0.1` are treated as the same version.
- Admin: Improved redaction of sensitive values in the admin activity log and configuration export.
- Admin: Fixed - Display of the PayPal IPN transactions table.
- **Core: PHP 8.6 compatibility: the database session handler has been updated, `session.use_strict_mode` is enabled by default, and return values have been removed from class and module constructors.**
- **Core: Trusted Proxy support, so the correct visitor IP address and HTTPS status are detected when the store is behind a load balancer, CDN or reverse proxy.  See the new `TRUSTED_PROXIES` setting in `dist-configure.php`**.  Setting [TRUSTED_PROXIES for Cloudflare](/user/security/moving_to_cloudflare/#74-zen-cart-builds-with-trusted_proxies) is discussed in the Cloudflare documentation.
- Core: Hostname lookups are no longer done on the storefront when `SESSION_IP_TO_HOST_ADDRESS` is false.
- Core: Spider detection updated: blank lines in `spiders.txt` can no longer cause every visitor to be treated as a spider, and several AI crawlers have been added.
- Core: The `robots_example.txt` file has been updated and expanded.
- Core: Faster session garbage collection.
- Core: Emails with invalid headers are rejected.
- Core: Fixed - HTML tag stripping when building text-only emails.
- Core: Non-breaking hyphens are converted to dashes in text-only emails.
- Core: Ajax handlers now restrict the HTTP methods they accept.
- Core: Ajax calls may now pass the security token in an `X-CSRF-Token` request header.
- Core: X-Content-Type-Options: nosniff header added to the `responsive_classic` and `template_default` versions of `html_header.php`.
- Core: Page names are escaped when building links.
- Core: Requests with malformed URLs, which send catalog parameters to pages that don't use them, are rejected early.
- Core: Long query strings are allowed on checkout pages, for payment modules which need them.
- Core: A warning is logged when a language file starts with a byte-order mark (BOM).
- Core: Improved handling of downloadable and customer-uploaded files.  Downloads are only available for orders whose status is within the Downloads Controller range.
- Core: Fixed - Settings override handling, and boolean/scalar values in saved template settings.
- Core: Fixed - Variable name conflict in `application_top.php`.
- Core: Encapsulated plugins may now provide a `psr4Autoload.php` file to register their own autoloaders.
- Core: Sideboxes, shipping modules and order total modules from disabled encapsulated plugins are no longer loaded.
- Core: Updated packages: PHPMailer 7.5.0, MobileDetect 4.11.0, BaconQrCode, Aura Autoload and PHP polyfills.
- **Installer: A clean install will no longer overwrite an existing store's configure files, or rebuild its database, using database settings which differ from the existing `configure.php`.  A reinstall into the same database still works; to install into a different database, delete the existing `configure.php` files first.**
- Installer: Stricter handling of form submissions and upgrade authorization; values written to generated configure files are escaped.
- **Payment: PayPal IPN handler hardening improvements.**
- Payment: An order is only created when a valid payment module has been selected.
- Payment: Idempotency guard added to Authorize.net to prevent duplicate charge submissions.
- Payment: PayPal RESTful updated to v2.1.3.
- Payment: Legacy PayPal fixes: create-account email for `paypalwpp`, debug logs and a missing constant in `paypaldp`, and auto-loaded observers are now included in `ipn_main_handler.php`.
- Plugins: POSM updated to v6.2.0.
- **Storefront: Gift certificate redemption, checkout spending and sending hardening.**
- Storefront: An order which has already been paid (e.g. via PayPal or an off-site gateway) is no longer turned away when the gift certificate balance falls short; a note is added to the order instead.
- Storefront: Fixed - Gift certificate recipient names containing characters such as `&` were double-escaped on the confirmation page and in emails.
- Storefront: Coupons are revalidated at checkout, so a coupon which lapses (use limit reached, time expired) between the payment page and order creation is no longer applied.
- Storefront: Per-product fixed-amount coupons no longer discount more than the value of the products they apply to, and respect the coupon's sale-item exclusion.
- Storefront: Throttling added to product reviews and gift certificate redemptions.
- Storefront: Guest checkout customers must create a full account before writing a review.
- Storefront: Non-captcha anti-spam checks added to the Ask a Question page.
- Storefront: Improved output escaping in the Contact Us email, order status page and account history page.
- Storefront: Hard cap on the number of different items in the cart, also applied when a saved basket is restored at login; restored cart attributes are sanitized.
- Storefront: Unnecessary category queries are skipped on cart, checkout and account pages.
- Storefront: A nonexistent `products_id` on a product info page now returns a 404 directly instead of redirecting to itself.
- Storefront: The "Sort by" dropdown on the product listing page may now be suppressed using `$show_sort_by_on_product_listing` in `site_specific_overrides.php`.
- Storefront: Fixed - Broken mobile menu in `responsive_classic`.
- Storefront: Fixed - Featured Categories page did not display any featured categories.
- Storefront: Fixed - "Call for price" products were still showing a price.
- Storefront: Fixed - "Buy Now" returned a 406 error when `HTTP_HOST` included a port.
- Storefront: Fixed - Search on prices when prices are displayed with tax.


## 2.2.2
The improvements in v2.2.2 include the following.  The changes which are most notable are bolded.

- Upgrade: Fix issue in `zc_install` version file.

## 2.2.1 

The improvements in v2.2.1 include the following.  The changes which are most notable are bolded.

- **Admin: Order statuses are now color coded.** See [Orders Status](/user/admin_pages/localization/orders_status#color-coding).  This change makes the [Admin > Orders](/user/admin_pages/customers/orders#colors) screen easier to scan. 
- Admin: Permit the saving of configuration values as HTML character codes.
- Admin: Updates to System Inspection plugin.
- **Admin: Additional images may now be specified in the database rather than using the older [filename matching mechanism](/user/images/image_filename_conventions/).  See [Additional Images Handling](/user/images/additional_images_database/) for details.**
- Admin: Customers page now has a legend explaining the icons used in the Authorized column.
- Admin: A sample cron job is provided for storeowners who wish to enable upcoming products at a specific time.  See [Cron Jobs within Zen Cart](/dev/admin/admin_cron/#existing-cron-jobs-within-zen-cart).
- **Admin: [Customer account activation](/user/orders/customer_approval/#customer-account-activation) for customer accounts added.  Stores may now require that new accounts authenticate their email addresses for fraud control.**
- Admin: The page Admins > Admin Page Registration has been removed.
- **Admin: Configuration screen now allows all values in a group to be updated at once.  See [Configuration in Zen Cart 2.2.x](/user/admin_pages/configuration/v2.2.0/).**
- Admin: Fixed - Payment modules with Zone restrictions could falsely show message "The configuration of the order's payment module has changed."
- Admin: Fixed - Undefined constant error in `includes/functions/functions_exchange_rates.php`.
- Admin: Payment, Shipping and Order Total Modules now grouped by status and sort order. 
- Admin: Plugin Manager Modules now grouped by status and sort order. 
- Admin: Fixed - Banner manager crashes when no image provided on update.
- Admin: Improvements in Sales Report with Graphs.
- Admin: TinyMCE added as the default admin  [HTML Editor](/user/running/html_editors). (CKEditor is locked at an older version; no updates planned.)
- Admin: Added capability to customize the upper right link bar using a notifier. 
- Admin: Fixed - Deprecated "Passing null to parameter #1" log created when viewing Admin Packingslip or Admin Invoice.
- Core: We are simplifying the distribution by removing Laravel.
- Core: Improved handling of `product` table records which do not have associated `products_description` records.
- The `DB_CHARSET` setting in the `dist-configure.php` files (Storefront and Admin) has been updated to `utf8mb4`, which is the character set your database should be using at this point.  If it isn't, see [Converting to UTF8MB4](/user/upgrading/convert_to_utf8/) for instructions.
- **Core: PayPal RESTful pulled in to core.  This updated integration is intended to replace the older PayPal integrations, which will be deprecated at some point in the future by PayPal.  All Zen Cart users are encouraged to upgrade.  For more information, see [PayPal RESTful](/user/payment/paypal_restful/).**
- Core: Improved PHP 8.4 compatibility. Note that plugins may require updating to run without warnings under PHP 8.4. 
- Core: Typo in notifier name `NOTIFY_ADMIN_INVOICE_HEADERS_AFTER_TAX` corrected.
- Core: Updates to POSM to support [Edit Orders 5.0](https://www.zen-cart.com/downloads.php?do=file&id=2400).
- Core: Correct PHP warnings when added product isn't POSM-managed 
- **Core: Password reset via URL (versus emailing a temporary password) is being added to the core.  Credit to forum users Numinix and Retched for inspiration.**
- Core: Improvements for International use.
- Extras: Curltester now includes REST API endpoints for USPS and PayPal. 
- Storefront: Wholesale customers are shown a header message acknowledging their wholesale status.
- Storefront: Tax descriptions may now be multilingual.
- Storefront: Password forgotten now disallowed for banned email addresses.
- Storefront: Correct `get_template_dir` loading behavior for CSS, JS and PHP.
- Storefront: Notifier added for additional product details.
- Storefront: Updated embedded MobileDetect to latest version for `responsive_classic` template.
- **Storefront: Updated - Refreshed look for responsive classic template.  See [this repo from contributor chadlly2003](https://github.com/chadlly2003/zencart_responsive_classic_redesign), and [the Responsive Classic Redesign help file](/user/template/responsive_classic_redesign/).**
- Storefront: Fixed - Customer's wholesale status captured when order is placed.
- Storefront: Fixed - PHP log created when empty shipping quote returned.
- Storefront: Fixed - JavaScript problems can occur when `gv_balance` is null. This is an important fix for JavaScript heavy checkouts (OPC, some payment modules).

---

{{% release_footer %}}
