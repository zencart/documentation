---
title: Encapsulated Plugin Class Autoloading
description: How class autoloading works in encapsulated plugins
aliases:
  - /dev/plugins/encapsulated/class_autoloading/
weight: 35 
layout: docs
---

## Class Autoloading
"_Class Autoloading_" means: "when I want to use a class, I simply attempt to instantiate it (ie: `new Foo()`) and PHP will automatically find the right file, load it (so I don't have to `include()` or `require()` it manually), and then do the requested creation of an instance of it". In most cases this is the best way.

Encapsulated plugins allow you to Autoload classes based on 2 scenarios.

 - Where the class follows PSR4 and the filename is the same as the class name (This is the best way). Naming should be CamelCased.
 - Where the filename is different to the class name (This should be rare).

## PSR4 based classes 

**Formula for catalog:**
- place your class in the plugin's `[version]/catalog/includes/classes/` directory
- name the class and its filename the same (ie: `catalog/includes/classes/DrawPrettyGraph.php` should contain a class named `DrawPrettyGraph`)
- set the `namespace`: `namespace Zencart\Plugins\Catalog\SalesGraphs;` if the plugin's directory is `zc_plugins/SalesGraphs`

**Formula for admin:** (basically, change "catalog" to "admin" for directory name and namespace)
- place your class in the plugin's `[version]/admin/includes/classes/` directory
- name the class and its filename the same (ie: `admin/includes/classes/DrawPrettyGraph.php` should contain a class named `DrawPrettyGraph`)
- set the `namespace`: `namespace Zencart\Plugins\Admin\SalesGraphs;` if the plugin's directory is `zc_plugins/SalesGraphs`

The last part of the namespace is the plugin's directory name under `zc_plugins`, with its first letter uppercased. It is not taken from the `pluginName` in the manifest.

### Example, for a plugin in `zc_plugins/SalesGraphs`:
#### Filename
`zc_plugins/SalesGraphs/vX.Y/admin/includes/classes/DrawPrettyGraph.php`
#### Contents
```php 
<?php
namespace Zencart\Plugins\Admin\SalesGraphs;

class DrawPrettyGraph
{
    public function output()
    {
        echo 'Look at my pretty graph!';
    }
}
```
#### Invoking
now in any file you can invoke it directly:
`$myGraph = (new Zencart\Plugins\Admin\SalesGraphs\DrawPrettyGraph)->output();`

Or if you'd like to split the namespace out separately to make lines shorter, use 2 steps:
- At the top of whatever file you wish to use it, add a line: `use Zencart\Plugins\Admin\SalesGraphs\DrawPrettyGraph;`
- Then call it: `$myGraph = (new DrawPrettyGraph)->output();`


## Custom class filenames and other autoloaders

When the filename of a class does not match the class name, or the plugin ships its own Composer `vendor` directory, the plugin has to register the extra autoloading itself.

The best situation is to avoid using custom class filenames, and to follow the standards provided above. Your IDE/editor will also be happier in such cases as well.

Since Zen Cart v2.2.3, a `psr4Autoload.php` file in the root of the plugin's version directory is loaded automatically on both the storefront and admin, right after the plugin's own namespaces are registered. The autoloader is available there as `$psr4Autoloader`, and `__DIR__` is the plugin's version directory.

From the example above, if we had a class filename of `class.some_weird_class_filename.php` and the class name was `myClass`:

```php
<?php
// zc_plugins/SalesGraphs/v1.0.0/psr4Autoload.php
/** @var \Aura\Autoload\Loader $psr4Autoloader */
$psr4Autoloader->setClassFile('Zencart\Plugins\Admin\SalesGraphs\myClass', __DIR__ . '/admin/includes/classes/class.some_weird_class_filename.php');
```

Then the class can be used anywhere:

```php
$myClass = new Zencart\Plugins\Admin\SalesGraphs\myClass();
$myClass->output();
```

This would output `'Look at my pretty graph!'`

The same file can register another namespace, or load a bundled Composer autoloader:

```php
<?php
$psr4Autoloader->addPrefix('Foo', __DIR__ . '/vendor/foo/foo-php/src');
// or
require __DIR__ . '/vendor/autoload.php';
```

On Zen Cart versions before v2.2.3, `psr4Autoload.php` is not loaded. Make the same `$psr4Autoloader->setClassFile()` call in the file that needs the class, after `application_top.php` has run, building the path from `DIR_FS_CATALOG . 'zc_plugins/SalesGraphs/'` and the plugin version.
