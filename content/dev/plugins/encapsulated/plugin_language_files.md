---
title: Encapsulated Plugin Installer Language Files
description: Adding installer language files to encapsulated plugins
aliases:
  - /dev/plugins/encapsulated/plugin_language_files/
weight: 20
layout: docs
---

## Plugin Installer Language Files

While most language constants for the plugin installer are managed internally there will be cases where a plugin needs to define some of its own language defines.

For example, if the plugin needs to test some pre-requisites before installing, the error messages for when those
pre-requisites fail will need to be defined.  In these cases the plugin system allows for loading custom language files.

**NOTE** These files use `define()` statements. The array-based language-file format is not supported here.

The main custom language file would reside in the `[plugin version directory]/Installer/languages/[language name]/main.php` file. It is loaded automatically before an install, upgrade or uninstall runs, in the admin user's current language. If that language has no `main.php`, the `english` one is loaded instead.

e.g.

- `zc_plugins`

    - PluginName

        - `v1.0.0`

            - `Installer`

                - `languages`

                    - `english`

                        - `main.php`


Only `main.php` is loaded automatically. To split installer defines into more files, `require_once` them from `main.php`, or from your `ScriptedInstaller` (using `$this->pluginDir . '/Installer/languages/...'`). The `loadInstallerLanguageFile()` method belongs to the core installer and cannot be called from a `ScriptedInstaller`.

Remember, we are talking here about language defines that are *only used during installation*. Loading of language files needed by the plugin itself are handled differently.
