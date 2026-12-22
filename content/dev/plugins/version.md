---
title: Checking Zen Cart Version in a Plugin
description: Determining which version of Zen Cart your plugin is running on
category: plugins
weight: 30
---

The function `zen_get_zcversion()` was created for this purpose. It returns the store's version as `PROJECT_VERSION_MAJOR . '.' . PROJECT_VERSION_MINOR`, e.g. `2.2.3`.

Compare versions with PHP's `version_compare()`, not with `>=` on the strings. A string comparison happens to work for current releases, but it would put `10.0.0` before `2.2.0`.

For example, to determine if you're running Zen Cart 2.2.0 or higher, use

```php
if (function_exists('zen_get_zcversion') && version_compare(zen_get_zcversion(), '2.2.0', '>=')) {
```

If you need to check for lower versions, use the defines from `includes/version.php`.

For example, if your code only runs on Zen Cart 1.5.6, use something like 

```php
if (PROJECT_VERSION_MAJOR == '1' && substr(PROJECT_VERSION_MINOR, 0, 3) == '5.6') {
  // you are running 1.5.6-1.5.6c
}
```

In some cases, it might make more sense to use `function_exists`.  For example, in Zen Cart 1.5.8, several functions were renamed.  To determine which function to call, rather than checking for the Zen Cart version, you could do something like this: 

```php
      if (function_exists('zen_draw_pulldown_products')) {
         echo zen_draw_pulldown_products(...); 
      } else {
         // 1.5.7 and below
         echo zen_draw_products_pull_down(...); 
      }
```
