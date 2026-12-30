---
title: Template-specific configuration settings
description: Using different configuration values for different templates
category: template
weight: 10
---

Settings under Admin > Configuration apply to the whole store, whichever template is active. If two templates need different values for the same setting, you don't have to change it by hand every time you switch. A template can supply its own values in one of two ways:

| | `template_settings.php` | `template_init.php` |
|---|---|---|
| Zen Cart versions | v2.0.0 and later | v1.5.8a through v2.x; removed in v3.0.0 |
| How it works | Overrides values while the template is in use | Updates the database when you select the template |
| Changes your Admin > Configuration values | No | Yes |
| Which settings it can change | Only those the code reads using `$tplSetting` | Any configuration setting |
| Works with [private template testing](/user/template/private_testing/) | Yes | No |

To change which template your store uses, see [Template Selection](/user/admin_pages/tools/template_selection/).

## Which one to use

- **Zen Cart v3.0.0 and later:** use `template_settings.php`; `template_init.php` is ignored. More of the code reads settings using `$tplSetting` than in v2.x, but not all of it, and your template's own files may not. If a value has no effect, modify the code as described in [Template Settings](/dev/storefront/template_settings/#requirements).
- **Zen Cart v2.x:** use `template_settings.php` if the code reads the setting using `$tplSetting`. Much of the v2.x code does not, including the code for the two settings used as examples below. For those settings, use `template_init.php`, or modify the code as described in [Template Settings](/dev/storefront/template_settings/#requirements).
- **Zen Cart v1.5.8a:** use `template_init.php`.

## Using `template_settings.php`

Add the values to `includes/templates/YOURTEMPLATE/template_settings.php`:

```php
$tpl_settings['PRODUCT_LISTING_COLUMNS_PER_ROW'] = '0';
```

This particular setting has no effect in an unmodified v2.x store; see [Which one to use](#which-one-to-use).

See [Template Settings](/dev/storefront/template_settings/) for full instructions.

## Using `template_init.php`

Create the file `includes/templates/YOURTEMPLATE/template_init.php`. It runs once, when you change a template to YOURTEMPLATE in Admin > Tools > Template Selection.

The changes are written to the database and are not undone when you switch away. Each template you switch between therefore needs its own `template_init.php` that sets the values it expects.

**Note:** Don't use `template_init.php` if your store uses different templates for different languages. The database values are shared, so one template's values would overwrite the other's.

To find the name of a setting, look it up on the [All Configuration Settings](/user/admin_pages/configuration/all/) page.

### Example: product listing columns

These files switch the product listing between [fluid mode](/user/template/listing_columns/) for the [Bootstrap](/user/template/bootstrap/) template and rows mode for the [Responsive Classic](/user/template/responsive_classic/) template.

`includes/templates/bootstrap/template_init.php`:

```php
<?php
// Settings for Bootstrap
$db->Execute("UPDATE " . TABLE_CONFIGURATION . " SET configuration_value='0' WHERE configuration_key = 'PRODUCT_LISTING_COLUMNS_PER_ROW'");
```

`includes/templates/responsive_classic/template_init.php`:

```php
<?php
// Settings for Responsive Classic
$db->Execute("UPDATE " . TABLE_CONFIGURATION . " SET configuration_value='1' WHERE configuration_key = 'PRODUCT_LISTING_COLUMNS_PER_ROW'");
```

### Example: CSS buttons

This turns off CSS buttons for an older template:

```php
<?php
// Settings for Older Template
$db->Execute("UPDATE " . TABLE_CONFIGURATION . " SET configuration_value='No' WHERE configuration_key = 'IMAGE_USE_CSS_BUTTONS'");
```

The `template_init.php` for your other templates should set the value back to `Yes`.

### Older Zen Cart versions

To use `template_init.php` on a version before v1.5.8a, merge [this PR](https://github.com/zencart/zencart/pull/5370/files) into your copy of `admin/template_select.php`.
