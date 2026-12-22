---
title: Converting a Plugin to the Encapsulated Architecture
description: Converting an older plugin to the encapsulated plugin architecture
aliases:
  - /dev/plugins/encapsulated/converting/
weight: 80
layout: docs
type: codepage
---

**Note** For simplicity, files like `license.txt`, `README.txt` and `docs` are omitted; no changes are made to those files, which are not deployed. 

Converting an older plugin to use the encapsulated architecture can be done following these steps: 

### 1. Create the plugin's file hierarchy. 

As a general rule, this just means moving the files you currently have in the plugin's top level folder under a new folder with the name `PluginName/vX.Y.Z`. 

For example, the [Mod List](https://www.zen-cart.com/downloads.php?do=file&id=2039) files, prior to conversion, were: 

```
./admin/includes/languages/english/extra_definitions/mod_list.php
./admin/includes/languages/english/mod_list.php
./admin/includes/extra_configures/mod_list.php
./admin/mod_list.php
```
**Note** On a live system the admin folder will have been renamed.

These become: 

```
./zc_plugins/ModList/v1.4.0/admin/includes/languages/english/extra_definitions/mod_list.php
./zc_plugins/ModList/v1.4.0/admin/includes/languages/english/mod_list.php
./zc_plugins/ModList/v1.4.0/admin/includes/extra_configures/mod_list.php
./zc_plugins/ModList/v1.4.0/admin/mod_list.php
```
**Note** It is not necessary to rename admin in the plugin directory hierarchy 

***For Zen Cart versions 2.1.0 and later, only array-based language files are supported for encapsulated plugins***.  Using the example above, the admin folder's files will be

```
./zc_plugins/ModList/v1.4.0/admin/includes/languages/english/extra_definitions/lang.mod_list.php
./zc_plugins/ModList/v1.4.0/admin/includes/languages/english/lang.mod_list.php
./zc_plugins/ModList/v1.4.0/admin/includes/extra_configures/mod_list.php
./zc_plugins/ModList/v1.4.0/admin/mod_list.php
```

### 2. Add the Manifest 

Create a [manifest file](/dev/plugins/encapsulated/manifests/). In our example, this will be placed in 

```
./zc_plugins/ModList/v1.4.0/manifest.php
```


### 3. Add the Plugin Installer script 

Create an [installer script](/dev/plugins/encapsulated/installer_classes/). 

In our example, this will be placed in 

```
./zc_plugins/ModList/v1.4.0/Installer/ScriptedInstaller.php
```

### 4. (optional) Create install and uninstall files 

If the installer script you created above did not do the SQL operations 
required by the plugin, you can use [plain SQL files](/dev/plugins/encapsulated/sql_installation/).  

In our example, these will be placed in 

```
./zc_plugins/ModList/v1.4.0/Installer/uninstall.sql
./zc_plugins/ModList/v1.4.0/Installer/install.sql
```

### 5. Remove old files and update documentation 

If you want to maintain an older version of the plugin for Zen Cart versions older than 1.5.7, keep that entirely separate from the encapsulated version that modern Zen Cart stores will use.

When you submit your update to the Plugins Library on zen-cart.com be sure to mark the versions of Zen Cart you've built the plugin for (and tested it on).

### 6. Final Result 

Now the file hierarchy looks  like this: 

```
./zc_plugins/ModList/v1.4.0/admin/includes/languages/english/extra_definitions/lang.mod_list.php
./zc_plugins/ModList/v1.4.0/admin/includes/languages/english/lang.mod_list.php
./zc_plugins/ModList/v1.4.0/admin/includes/extra_configures/mod_list.php
./zc_plugins/ModList/v1.4.0/admin/mod_list.php
./zc_plugins/ModList/v1.4.0/manifest.php
./zc_plugins/ModList/v1.4.0/Installer/uninstall.sql
./zc_plugins/ModList/v1.4.0/Installer/ScriptedInstaller.php
./zc_plugins/ModList/v1.4.0/Installer/install.sql
```

If the plugin also had non-admin files, you'd use a `catalog` directory to hold those. See the rest of the Encapsulated plugin docs for more details.


<hr>

### Things to watch for in the conversion 

#### Scope of variables in `extra_configures` and `extra_datafiles`

In the encapsulated plugin architecture, the files in `extra_configures` and `extra_datafiles` are loaded from inside a method of the `FileSystem` class, 
and therefore any variables they create are local to that method and not in the global scope.

This means if you have a file that was in `admin/includes/extra_configures/my_plugin.php` which created a variable (say, `$my_list`), this variable will not be available to the plugin anymore.  

Some options for overcoming this are: 

- Move the logic to a page specific init file. 

- Make the variables into defined constants (which by definition have global scope). 

#### Explicit `include` or `require` of storefront files 

TBD 
