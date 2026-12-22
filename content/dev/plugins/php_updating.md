---
title: Updating Plugins for Newer PHP Versions
description: Migration guidance for newer PHP versions
category: plugins
weight: 85
---

The Zen Cart core is updated for the current release of PHP as each release is done.  You can see the mapping from Zen Cart version to PHP version in the [server requirements](/user/first_steps/server_requirements/#php-version) document.

But what about plugins?  

Well, updating plugins needs to be done by the community.  The first person to check with, of course, would be the plugin author, but they may not be able to do the work (for whatever reason). In this case, it could be an [orphan plugin that needs adoption](/dev/plugins/adoption/) ... or collaboration.  

See [PHP version additions and deprecations](/dev/php/php_version_deprecations/) for a high-level summary of changes between PHP versions.

The following guidance is available for upgraders from PHP.net: 

- [Migrating from PHP 8.5.x to PHP 8.6.x](https://www.php.net/manual/en/migration86.php)
- [Migrating from PHP 8.4.x to PHP 8.5.x](https://www.php.net/manual/en/migration85.php)
- [Migrating from PHP 8.3.x to PHP 8.4.x](https://www.php.net/manual/en/migration84.php)
- [Migrating from PHP 8.2.x to PHP 8.3.x](https://www.php.net/manual/en/migration83.php)
- [Migrating from PHP 8.1.x to PHP 8.2.x](https://www.php.net/manual/en/migration82.php)
- [Migrating from PHP 8.0.x to PHP 8.1.x](https://www.php.net/manual/en/migration81.php)
- [Migrating from PHP 7.4.x to PHP 8.0.x](https://www.php.net/manual/en/migration80.php)
- [Migrating from PHP 7.3.x to PHP 7.4.x](https://www.php.net/manual/en/migration74.php)
- [Migrating from PHP 7.2.x to PHP 7.3.x](https://www.php.net/manual/en/migration73.php)
- [Migrating from PHP 7.1.x to PHP 7.2.x](https://www.php.net/manual/en/migration72.php)
- [Migrating from PHP 7.0.x to PHP 7.1.x](https://www.php.net/manual/en/migration71.php)
- [Migrating from PHP 5.6.x to PHP 7.0.x](https://www.php.net/manual/en/migration70.php)

Please also see
- [Upgrading plugins to work with 1.5.8/PHP 8.0+](/dev/plugins/upgrading_to_158/)
