---
title: Encapsulated Plugin Directory Structure
description: Directory layout and naming conventions for encapsulated plugins
aliases:
  - /dev/plugins/encapsulated/directory_structure/
weight: 1 
layout: docs
---

## Directory Structure

Encapsulated plugins reside in the `zc_plugins` directory and have a versioned subdirectory. This allows for simpler upgrades and the possibility of downgrading as well.

Note that in these plugins the `admin` directory *must* be called `admin` here (NOT renamed) and the `catalog` sub-directory contains the storefront files.

e.g.

- `zc_plugins`
    - `PluginName`
        - `v1.0.0`
            - `manifest.php`
            - `database_tables.php` (auto loads for both catalog and admin, since ZC v2.2.0)
            - `filenames.php` (auto loads for both catalog and admin, since ZC v2.2.0)
            - `psr4Autoload.php` (auto loads for both catalog and admin, since ZC v2.2.3; see [Class Autoloading](/dev/plugins/encapsulated/class_autoloading/))
            - `vendor`  (if distributing a composer-package-driven vendor directory; load its autoloader from `psr4Autoload.php`)
            - `Installer`
                - `languages`
                    - `english`
            - `admin`
                - (admin page files, e.g. `my_page.php`)
                - `includes`
                    - `auto_loaders`
                    - `classes`
                      - `observers`
                    - `css`
                    - `extra_configures`
                    - `extra_datafiles`
                    - `functions`
                        - `extra_functions`
                    - `init_includes`
                    - `javascript`
                    - `languages`
                        - `english`
                            - `extra_definitions`
            - `catalog`
                - `includes`
                  - `auto_loaders`
                  - `classes`
                    - `ajax`
                    - `observers`
                  - `extra_configures`
                  - `extra_datafiles`
                  - `functions`
                    - `extra_functions`
                  - `init_includes`
                  - `languages`
                    - `english`
                      - `extra_definitions`
                  - `modules`
                    - `order_total`
                    - `pages`
                    - `payment`
                    - `shipping`
                    - `sideboxes`
                  - `templates`
                    - `default`
                      - `common` (note that only *additional* common files will be loaded!)
                      - `css`
                      - `images`
                      - `jscript`
                      - `templates`
        - `v1.0.1`
            - Uses a similar structure to `v1.0.0`, with any files added/modified/removed since that version
            - EVERY subsequent version MUST BE able to exist on its own without any prior versions installed. ie: must be a complete fileset.

***Notes***:

1. The `Installer` folder is optional; you can embed the installation logic in your plugin if you prefer.  See [Installer Classes](/dev/plugins/encapsulated/installer_classes/) and [Plugin SQL Installation](/dev/plugins/encapsulated/sql_installation/) for details on using the `Installer` folder. 

2. Admin pages load the plugin's JavaScript and CSS by name. For an admin page `admin/rewards.php`, the plugin's `admin/includes/javascript/rewards.js` is loaded, as well as any file matching `admin/includes/javascript/rewards_*.js`, e.g. `rewards_sha-256.js`. A `.php` file with the same name (`rewards.php`, `rewards_*.php`) in that directory is included instead of linked, for scripts that need PHP. Files named `global_jscript*.js` or `global_jscript*.php` load on every admin page. CSS follows the same pattern in `admin/includes/css/`: `rewards.css`, `rewards_*.css` and `rewards_*.php` for the page, and `global_stylesheet*.css` for every admin page.

3. Since Zen Cart v2.1.0, payment, shipping and order-total modules in `catalog/includes/modules/payment/`, `shipping/` and `order_total/` are found and loaded alongside the core ones, both on the admin's `Modules` pages and during checkout. A plugin module with the same filename as a core module overrides it. The bundled PayPal RESTful plugin (`zc_plugins/PayPalRestful/`) ships its payment module this way.
