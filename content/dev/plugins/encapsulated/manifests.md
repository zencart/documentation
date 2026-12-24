---
title: Encapsulated Plugin Manifest Files
description: Defining manifest files for encapsulated plugins
aliases:
  - /dev/plugins/encapsulated/manifests/
weight: 10
layout: docs
---

## Manifest Files

Each plugin must have a `manifest.php` file in the root of its version directory.

e.g. 

  - zc_plugins
    - myPlugin
      -  v1.0.0
         - manifest.php
      
      

An example manifest file would look like:

```php
<?php
return [
    'pluginVersion' => 'v1.0.0',
    'pluginName' => 'Display logs',
    'pluginDescription' => 'Display and manage Zen Cart log files.',
    'pluginAuthor' => 'Vinos de Frutas Tropicales (lat9)',
    'pluginId' => 1583, // ID from Zen Cart forum
    'zcVersions' => ['v210', 'v211', 'v220', 'v221', 'v222'],
    'minZcVersion' => '2.1.0', // optional; the oldest Zen Cart release this plugin can be installed on
    'changelog' => '', // online URL (eg github release tag page, or changelog file there) or local filename only, ie: changelog.txt (in same dir as this manifest file)
    'github_repo' => '', // url
    'pluginGroups' => [], // optional
];
```

### pluginVersion

The version of this plugin. It should match the version number entered when submitting the plugin to the Plugins Library on the Zen Cart forum.

### pluginName

A human readable string for the name of the plugin.

### pluginDescription

A human readable string describing the plugin.

Flagrant advertising is not permitted.

### pluginAuthor

A human readable string for the plugin author.

### PluginId

The Plugin ID number assigned by the Zen Cart forum site when submitting the plugin for review. This is used by the store's Plugin Manager to check for whether new versions have been submitted.

You can find this number in the plugin detail page after submission:

![Plugin ID Number](/images/plugin-id-number.png)

The Plugin Manager only alerts the storeowner about new versions of this plugin if the store's Zen Cart version matches one of the versions specified in the Zen Cart Plugins Library.  

Set `pluginId` to `0` if you're writing a plugin that you're not submitting to the Zen Cart Plugins Library. (eg: a commercial plugin)

### changelog

Online URL (eg github release tag page, or changelog file there) or local filename only, ie: changelog.txt (in same dir as this manifest file)

### github_repo

A link to the plugin's github repo, if one exists.

### zcVersions

An array of the Zen Cart versions the plugin supports. (eg: `['v157']`, or `['v157','v158']`). Note the `v` prefix and the 3 digits and the lack of decimals ("`.`").

Zen Cart records this list but does not check it, so it does not stop a plugin from being installed on a version it doesn't support. To enforce a minimum, use [`minZcVersion`](#minzcversion). Keep `zcVersions` in the manifest anyway, since the Plugin Manager still reads it when registering the plugin.

### minZcVersion

Optional. Since Zen Cart v3.0.0, the oldest Zen Cart release the plugin can be installed on. Plugin Manager checks it before installing or upgrading the plugin, and refuses to continue on an older store, showing:

> This plugin requires Zen Cart v3.1.0 or later; this site is running v3.0.0.

In that case neither `install.sql` nor the installer class's install or upgrade code runs. No installer class is needed for the check, so it protects SQL-only plugins too.

Write a release number with at least a major and a minor part, with or without a leading `v`: `'3.0.0'`, `'v3.0.0'` and `'3.0'` are all accepted, and `'3.0'` means `3.0.0`. A pre-release suffix (`-dev`, `-alpha`, `-beta`, `-rc`) is ignored, and a pre-release build of a version meets a minimum of that version, so a plugin requiring `3.0.0` can be installed on `3.0.0-alpha`. Other suffixes, such as `-pl`, `-hotfix` or a letter (`1.5.8a`), are not accepted in a minimum.

A value that isn't a version, such as the `zcVersions` style `'v300'`, does not switch the check off. It blocks the install with an "invalid minimum Zen Cart version" message, so test your manifest on a supported store before publishing.

Omit the key, or leave it empty, if the plugin has no minimum.

Zen Cart releases before v3.0.0 ignore `minZcVersion`, so a minimum of `3.0.0` or lower never blocks anything; it still records the requirement. To stop an install on an older store, use a version check in the plugin's installer class, as described below, and state the requirement in the plugin's readme.

#### Minimum version in an installer class

Since Zen Cart v3.0.0, if the manifest has no `minZcVersion`, Plugin Manager instead uses a `MIN_ZC_VERSION` constant on the plugin's `ScriptedInstaller` class, if it has one (`protected` or `public`; a `private` constant is not seen). The manifest key is preferred.

```php
class ScriptedInstaller extends ScriptedInstallBase
{
    protected const MIN_ZC_VERSION = '2.2.0';
}
```

Releases before v3.0.0 do not read the constant either. A plugin that must refuse to install on them needs its own check in `executeInstall()` and `executeUpgrade()`, comparing the store's `PROJECT_VERSION_MAJOR . '.' . PROJECT_VERSION_MINOR` with `version_compare()` and adding an error to `$this->errorContainer` when the store is too old. See [`zc_plugins/POSM/v6.2.0/Installer/ScriptedInstaller.php` in Zen Cart v2.2.3](https://github.com/zencart/zencart/blob/2.2/zc_plugins/POSM/v6.2.0/Installer/ScriptedInstaller.php) for a working example of the constant and the class's declaration and the various calls to its `zcVersionIsSupported()` method.

For conditions beyond a simple minimum, since Zen Cart v3.0.0 an installer's `validateInstall()` or `validateUpgrade()` can call `$this->meetsMinimumZcVersion('3.1.0')`, which records the same error as the manifest check and returns `false` if the store is older. See [Installer Classes](/dev/plugins/encapsulated/installer_classes/).

### pluginGroups

`not currently supported` but will eventually support filtering the display of plugins in the admin.
