---
title: Changed Files in Version 2.1.0
description: A list of file and folder changes in Zen Cart 2.1.0
category: release
weight: 100
layout: docs
noindex: yes
---


{{% release_welcome %}}

Zen Cart® Version 2.1.x
=======================

For a listing of what is new in this release, please see the [whatsnew_2.1.x](/release/whatsnew_2.1.0) file.  
You may also consult the [Zen Cart® Support Forum](https://www.zen-cart.com/forumdisplay.php?2-Zen-Cart-Release-Announcements).  
Consult the online docs for Release-Specific considerations to note regarding this version. [https://docs.zen-cart.com/user/upgrading/](https://docs.zen-cart.com/user/upgrading/)  
  
A detailed list of all edits to all files can be seen on Github at:  
[v2.0.0...v2.1.0](https://github.com/zencart/zencart/compare/v2.0.0...v2.1.0)  


----
All Changes in v2.1.1
=======================
See the 2.1.1 patch information in the [Security Patch page](/user/about_us/security_releases/).

----
CHANGED Files in v2.1.0
=======================

- admin/admin_account.php
- admin/attributes_controller.php
- admin/banner_manager.php
- admin/categories.php
- admin/category_product_listing.php
- admin/configuration.php
- admin/coupon_admin.php
- admin/customers.php
- admin/downloads_manager.php
- admin/ezpages.php
- admin/featured.php
- admin/includes/admin_html_head.php
- admin/includes/application_bootstrap.php
- admin/includes/application_bottom.php
- admin/includes/application_top.php
- admin/includes/auto_loaders/config.core.php
- admin/includes/ckeditor.php
- admin/includes/classes/WhosOnline.php
- admin/includes/classes/class.admin.zcObserverLogEventListener.php
- admin/includes/classes/class.admin.zcObserverLogWriterDatabase.php
- admin/includes/classes/class.admin.zcObserverLogWriterTextfile.php
- admin/includes/classes/observers/auto.search_box.php
- admin/includes/classes/stats_sales_report_graph.php
- admin/includes/css/stylesheet.css
- admin/includes/functions/admin_access.php
- admin/includes/functions/functions_help.php
- admin/includes/functions/general.php
- admin/includes/functions/html_output.php
- admin/includes/header.php
- admin/includes/init_includes/init_admin_auth.php
- admin/includes/init_includes/init_general_funcs.php
- admin/includes/init_includes/init_languages.php
- admin/includes/init_includes/init_sanitize.php
- admin/includes/init_includes/init_sessions.php
- admin/includes/javascript/flot/jquery.flot.js
- admin/includes/javascript/flot/jquery.flot.min.js
- admin/includes/javascript/jquery-ui-i18n.min.js
- admin/includes/javascript/jquery.min.js
- admin/includes/javascript/jquery.min.map
- admin/includes/javascript/product.php
- admin/includes/javascript_loader.php
- admin/includes/keepalive_module.php
- admin/includes/languages/english/lang.admin_account.php
- admin/includes/languages/english/lang.attributes_controller.php
- admin/includes/languages/english/lang.banner_manager.php
- admin/includes/languages/english/lang.banner_statistics.php
- admin/includes/languages/english/lang.category_product_listing.php
- admin/includes/languages/english/lang.coupon_admin.php
- admin/includes/languages/english/lang.coupon_referrers.php
- admin/includes/languages/english/lang.customers.php
- admin/includes/languages/english/lang.email_extras.php
- admin/includes/languages/english/lang.ezpages.php
- admin/includes/languages/english/lang.gv_mail.php
- admin/includes/languages/english/lang.index.php
- admin/includes/languages/english/lang.layout_controller.php
- admin/includes/languages/english/lang.media_manager.php
- admin/includes/languages/english/lang.media_types.php
- admin/includes/languages/english/lang.modules.php
- admin/includes/languages/english/lang.music_genre.php
- admin/includes/languages/english/lang.options_values_manager.php
- admin/includes/languages/english/lang.orders.php
- admin/includes/languages/english/lang.password_forgotten.php
- admin/includes/languages/english/lang.paypal.php
- admin/includes/languages/english/lang.plugin_manager.php
- admin/includes/languages/english/lang.product.php
- admin/includes/languages/english/lang.products_price_manager.php
- admin/includes/languages/english/lang.record_artists.php
- admin/includes/languages/english/lang.record_company.php
- admin/includes/languages/english/lang.sqlpatch.php
- admin/includes/languages/english/lang.template_select.php
- admin/includes/languages/english/lang.users.php
- admin/includes/languages/lang.english.php
- admin/includes/modules/collect_info.php
- admin/includes/modules/copy_product_confirm.php
- admin/includes/modules/delete_product.php
- admin/includes/modules/delete_product_confirm.php
- admin/includes/modules/document_general/collect_info.php
- admin/includes/modules/document_product/collect_info.php
- admin/includes/modules/move_product_confirm.php
- admin/includes/modules/product_free_shipping/collect_info.php
- admin/includes/modules/product_music/collect_info.php
- admin/includes/modules/products_previous_next.php
- admin/includes/modules/products_previous_next_display.php
- admin/includes/modules/search_box.php
- admin/includes/modules/update_product.php
- admin/includes/stylesheet.css
- admin/index_setup_wizard.php
- admin/invoice.php
- admin/languages.php
- admin/layout_controller.php
- admin/manufacturers.php
- admin/media_manager.php
- admin/modules.php
- admin/option_name.php
- admin/options_values_manager.php
- admin/orders.php
- admin/packingslip.php
- admin/plugin_manager.php
- admin/product.php
- admin/product_types.php
- admin/products_price_manager.php
- admin/profiles.php
- admin/reviews.php
- admin/salemaker.php
- admin/specials.php
- admin/sqlpatch.php
- admin/stats_products_lowstock.php
- admin/stats_products_purchased.php
- admin/template_select.php
- admin/users.php
- admin/whos_online.php
- includes/templates/classic/images/scr_template_default.jpg
- includes/templates/responsive_classic/images/scr_responsive_classic.jpg
- includes/application_top.php
- includes/auto_loaders/config.core.php
- includes/auto_loaders/paypal_ipn.core.php
- includes/classes/Coupon.php
- includes/classes/CouponValidation.php
- includes/classes/Customer.php
- includes/classes/FileSystem.php
- includes/classes/InitSystem.php
- includes/classes/PluginManager.php
- includes/classes/PluginSupport/BasePluginInstaller.php
- includes/classes/PluginSupport/Installer.php
- includes/classes/PluginSupport/InstallerFactory.php
- includes/classes/PluginSupport/PluginErrorContainer.php
- includes/classes/PluginSupport/ScriptedInstallHelpers.php
- includes/classes/PluginSupport/ScriptedInstaller.php
- includes/classes/PluginSupport/ScriptedInstallerFactory.php
- includes/classes/ResourceLoaders/AdminArraysLanguageLoader.php
- includes/classes/ResourceLoaders/AdminFilesLanguageLoader.php
- includes/classes/ResourceLoaders/ArraysLanguageLoader.php
- includes/classes/ResourceLoaders/BaseLanguageLoader.php
- includes/classes/ResourceLoaders/CatalogArraysLanguageLoader.php
- includes/classes/ResourceLoaders/CatalogFilesLanguageLoader.php
- includes/classes/ResourceLoaders/FilesLanguageLoader.php
- includes/classes/ResourceLoaders/LanguageLoader.php
- includes/classes/ResourceLoaders/LanguageLoaderFactory.php
- includes/classes/ResourceLoaders/PageLoader.php
- includes/classes/ResourceLoaders/SideboxFinder.php
- includes/classes/ViewBuilders/DerivedItemsManager.php
- includes/classes/ViewBuilders/PluginManagerController.php
- includes/classes/ViewBuilders/PluginManagerDataSource.php
- includes/classes/cache.php
- includes/classes/class.zcPassword.php
- includes/classes/currencies.php
- includes/classes/db/mysql/query_factory.php
- includes/classes/order.php
- includes/classes/order_total.php
- includes/classes/payment.php
- includes/classes/products.php
- includes/classes/pulldown.php
- includes/classes/query_cache.php
- includes/classes/shipping.php
- includes/classes/shopping_cart.php
- includes/classes/sniffer.php
- includes/classes/template_func.php
- includes/classes/traits/NotifierManager.php
- includes/classes/traits/ObserverManager.php
- includes/classes/vendors/Mobile-Detect/MobileDetect.json
- includes/classes/vendors/Mobile-Detect/README.md
- includes/classes/vendors/Mobile-Detect/composer.json
- includes/classes/vendors/Mobile-Detect/src/Cache/CacheException.php
- includes/classes/vendors/Mobile-Detect/src/MobileDetect.php
- includes/database_tables.php
- includes/extra_datafiles/dist-site_specific_overrides.php
- includes/filenames.php
- includes/functions/banner.php
- includes/functions/database.php
- includes/functions/featured.php
- includes/functions/functions_addresses.php
- includes/functions/functions_attributes.php
- includes/functions/functions_categories.php
- includes/functions/functions_customers.php
- includes/functions/functions_dates.php
- includes/functions/functions_email.php
- includes/functions/functions_error_handling.php
- includes/functions/functions_ezpages.php
- includes/functions/functions_files.php
- includes/functions/functions_general.php
- includes/functions/functions_general_shared.php
- includes/functions/functions_lookups.php
- includes/functions/functions_prices.php
- includes/functions/functions_products.php
- includes/functions/functions_search.php
- includes/functions/functions_strings.php
- includes/functions/functions_templates.php
- includes/functions/functions_urls.php
- includes/functions/html_output.php
- includes/functions/password_funcs.php
- includes/functions/php_polyfills.php
- includes/functions/sessions.php
- includes/init_includes/init_common_elements.php
- includes/init_includes/init_non_db_settings.php
- includes/init_includes/init_observers.php
- includes/init_includes/init_sanitize.php
- includes/init_includes/init_sessions.php
- includes/init_includes/init_templates.php
- includes/languages/english/html_includes/classic/define_checkout_success.php
- includes/languages/english/html_includes/classic/define_conditions.php
- includes/languages/english/html_includes/classic/define_contact_us.php
- includes/languages/english/html_includes/classic/define_discount_coupon.php
- includes/languages/english/html_includes/classic/define_page_2.php
- includes/languages/english/html_includes/classic/define_page_3.php
- includes/languages/english/html_includes/classic/define_page_4.php
- includes/languages/english/html_includes/classic/define_page_not_found.php
- includes/languages/english/html_includes/classic/define_privacy.php
- includes/languages/english/html_includes/classic/define_shippinginfo.php
- includes/languages/english/html_includes/classic/define_shopping_cart.php
- includes/languages/english/html_includes/define_accessibility.php
- includes/languages/english/html_includes/define_checkout_success.php
- includes/languages/english/html_includes/define_conditions.php
- includes/languages/english/html_includes/define_contact_us.php
- includes/languages/english/html_includes/define_discount_coupon.php
- includes/languages/english/html_includes/define_page_2.php
- includes/languages/english/html_includes/define_page_3.php
- includes/languages/english/html_includes/define_page_4.php
- includes/languages/english/html_includes/define_privacy.php
- includes/languages/english/html_includes/define_shippinginfo.php
- includes/languages/english/html_includes/responsive_classic/define_conditions.php
- includes/languages/english/html_includes/responsive_classic/define_contact_us.php
- includes/languages/english/html_includes/responsive_classic/define_page_not_found.php
- includes/languages/english/lang.gv_send.php
- includes/languages/english/lang.index.php
- includes/languages/english/lang.order_status.php
- includes/languages/english/modules/payment/lang.authorizenet_aim.php
- includes/languages/english/modules/payment/lang.paypaldp.php
- includes/languages/english/modules/payment/lang.paypalwpp.php
- includes/languages/english/responsive_classic/lang.index.php
- includes/languages/lang.english.php
- includes/main_cart_actions.php
- includes/modules/additional_images.php
- includes/modules/also_purchased_products.php
- includes/modules/categories_tabs.php
- includes/modules/create_account.php
- includes/modules/ezpages_bar_footer.php
- includes/modules/ezpages_bar_header.php
- includes/modules/featured_products.php
- includes/modules/new_products.php
- includes/modules/order_total/ot_coupon.php
- includes/modules/order_total/ot_group_pricing.php
- includes/modules/order_total/ot_gv.php
- includes/modules/order_total/ot_loworderfee.php
- includes/modules/pages/ask_a_question/header_php.php
- includes/modules/pages/brands/header_php.php
- includes/modules/pages/contact_us/header_php.php
- includes/modules/pages/document_general_info/header_php.php
- includes/modules/pages/document_general_info/main_template_vars.php
- includes/modules/pages/document_product_info/header_php.php
- includes/modules/pages/document_product_info/main_template_vars.php
- includes/modules/pages/index/main_template_vars.php
- includes/modules/pages/login/header_php.php
- includes/modules/pages/order_status/header_php.php
- includes/modules/pages/product_free_shipping_info/header_php.php
- includes/modules/pages/product_free_shipping_info/main_template_vars.php
- includes/modules/pages/product_info/header_php.php
- includes/modules/pages/product_info/main_template_vars.php
- includes/modules/pages/product_music_info/header_php.php
- includes/modules/pages/product_music_info/main_template_vars.php
- includes/modules/pages/products_new/header_php.php
- includes/modules/pages/search_result/header_php.php
- includes/modules/pages/unsubscribe/header_php.php
- includes/modules/payment/authorizenet.php
- includes/modules/payment/authorizenet_aim.php
- includes/modules/payment/paypal/paypal_curl.php
- includes/modules/payment/paypal/paypalwpp_admin_notification.php
- includes/modules/payment/paypaldp.php
- includes/modules/payment/paypalwpp.php
- includes/modules/product_listing.php
- includes/modules/responsive_classic/ezpages_bar_header.php
- includes/modules/responsive_classic/product_listing.php
- includes/modules/shipping/flat.php
- includes/modules/shipping/freeoptions.php
- includes/modules/shipping/freeshipper.php
- includes/modules/shipping/item.php
- includes/modules/shipping/perweightunit.php
- includes/modules/shipping/storepickup.php
- includes/modules/shipping/table.php
- includes/modules/shipping/zones.php
- includes/modules/shipping_estimator.php
- includes/modules/sideboxes/best_sellers.php
- includes/modules/sideboxes/ezpages.php
- includes/modules/sideboxes/information.php
- includes/modules/sideboxes/whats_new.php
- includes/modules/specials_index.php
- includes/modules/upcoming_products.php
- includes/psr4Autoload.php
- includes/templates/responsive_classic/common/html_header.php
- includes/templates/responsive_classic/common/tpl_footer.php
- includes/templates/responsive_classic/common/tpl_main_page.php
- includes/templates/responsive_classic/css/responsive_default.css
- includes/templates/responsive_classic/css/responsive_mobile.css
- includes/templates/responsive_classic/css/responsive_tablet.css
- includes/templates/responsive_classic/css/stylesheet.css
- includes/templates/responsive_classic/css/stylesheet_colors.css
- includes/templates/responsive_classic/jscript/jquery.matchHeight.js
- includes/templates/responsive_classic/jscript/jquery.min.js
- includes/templates/responsive_classic/jscript/jquery.min.map
- includes/templates/responsive_classic/jscript/jquery.mmenu.min.all.js
- includes/templates/responsive_classic/jscript/jscript_responsive_framework.php
- includes/templates/responsive_classic/sideboxes/tpl_categories.php
- includes/templates/responsive_classic/sideboxes/tpl_reviews_random.php
- includes/templates/responsive_classic/template_info.php
- includes/templates/responsive_classic/templates/tpl_modules_mobile_menu.php
- includes/templates/responsive_classic/templates/tpl_product_info_display.php
- includes/templates/template_default/common/html_header.php
- includes/templates/template_default/common/tpl_footer.php
- includes/templates/template_default/common/tpl_main_page.php
- includes/templates/template_default/css/stylesheet.css
- includes/templates/template_default/jscript/jquery.min.js
- includes/templates/template_default/jscript/jquery.min.map
- includes/templates/template_default/sideboxes/tpl_banner_box_all.php
- includes/templates/template_default/sideboxes/tpl_best_sellers.php
- includes/templates/template_default/sideboxes/tpl_categories.php
- includes/templates/template_default/sideboxes/tpl_featured.php
- includes/templates/template_default/sideboxes/tpl_reviews_random.php
- includes/templates/template_default/sideboxes/tpl_search.php
- includes/templates/template_default/sideboxes/tpl_search_header.php
- includes/templates/template_default/sideboxes/tpl_specials.php
- includes/templates/template_default/sideboxes/tpl_whats_new.php
- includes/templates/template_default/templates/tpl_account_history_info_default.php
- includes/templates/template_default/templates/tpl_brands_default.php
- includes/templates/template_default/templates/tpl_document_general_info_display.php
- includes/templates/template_default/templates/tpl_document_product_info_display.php
- includes/templates/template_default/templates/tpl_gv_faq_default.php
- includes/templates/template_default/templates/tpl_index_default.php
- includes/templates/template_default/templates/tpl_modules_categories_tabs.php
- includes/templates/template_default/templates/tpl_modules_shipping_estimator.php
- includes/templates/template_default/templates/tpl_order_status_default.php
- includes/templates/template_default/templates/tpl_product_free_shipping_info_display.php
- includes/templates/template_default/templates/tpl_product_info_display.php
- includes/templates/template_default/templates/tpl_product_music_info_display.php
- includes/templates/template_default/templates/tpl_site_map_default.php
- includes/templates/template_default/templates/tpl_zc_install_suggested_default.php
- includes/templates/template_default/templates/tpl_zc_phpupgrade_default.php
- includes/version.php


NEW Folders in v2.1.0
=====================

For each of these, assume the entire directory is new.

- admin/includes/fontawesome
- admin/includes/fonts
- includes/classes/vendors/
- laravel
- vendor
- zc_install
- zc_plugins

NEW Files in v2.1.0
===================


- admin/featured_categories.php
- admin/includes/classes/MultiFactorAuth.php
- admin/includes/css/define_pages_editor.css
- admin/includes/css/layout_controller.css
- admin/includes/functions/functions_mfa.php
- admin/includes/javascript/customers.php
- admin/includes/languages/english/lang.featured_categories.php
- admin/includes/languages/english/lang.mfa.php
- admin/mfa.php
- includes/classes/Category.php
- includes/classes/Product.php
- includes/classes/ResourceLoaders/ModuleFinder.php
- includes/classes/ZenShipping.php
- includes/classes/traits/InteractsWithPlugins.php
- includes/languages/english/html_includes/classic/define_about_us.php
- includes/languages/english/html_includes/classic/define_accessibility.php
- includes/languages/english/html_includes/classic/define_ask_a_question.php
- includes/languages/english/html_includes/responsive_classic/define_accessibility.php
- includes/languages/english/html_includes/responsive_classic/define_ask_a_question.php
- includes/languages/english/lang.featured_categories.php
- includes/modules/ezpages_mobile.php
- includes/modules/featured_categories.php
- includes/modules/hreflang.php
- includes/modules/pages/featured_categories/header_php.php
- includes/modules/sideboxes/featured_categories.php
- includes/templates/responsive_classic/jscript/jquery.matchHeight-min.js
- includes/templates/responsive_classic/jscript/jquery.mmenu.oncanvas.min.js
- includes/templates/responsive_classic/templates/tpl_product_info_display_details.php
- includes/templates/responsive_classic/templates/tpl_product_music_info_display_details.php
- includes/templates/responsive_classic/templates/tpl_product_music_info_display_extra.php
- includes/templates/template_default/common/html_header_css_loader.php
- includes/templates/template_default/common/html_header_js_loader.php
- includes/templates/template_default/sideboxes/tpl_featured_categories.php
- includes/templates/template_default/templates/tpl_featured_categories_default.php
- includes/templates/template_default/templates/tpl_modules_featured_categories.php
- includes/templates/template_default/templates/tpl_product_info_display_details.php
- includes/templates/template_default/templates/tpl_product_music_info_display_details.php
- includes/templates/template_default/templates/tpl_product_music_info_display_extra.php

DELETED Files in 2.1.0 (since v2.0.1)
=====================================
- includes/classes/boxes.php
- includes/initsystem.php
- includes/modules/extra_definitions.php
- admin/includes/initsystem.php
 

---

{{% release_footer %}}

