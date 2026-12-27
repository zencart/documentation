---
title: Product Types
description: Creating custom products with different data requirements
aliases:
  - /dev/code/product_types/
category: admin_pages
weight: 10
---

A product type lets a group of products collect, store and display information that other products don't have. For example, a music CD needs an artist, record company and genre, while a garden bench does not.

Each product belongs to exactly one product type (`products.products_type`). The type decides:

- which admin files are used to edit, copy, move and delete the product,
- which storefront page displays the product (`[handler]_info`),
- which layout settings (the "Edit Layout" switches under `Catalog > Product Types`) apply to it,
- whether the storefront offers the product for sale (add-to-cart and Buy Now buttons).

Zen Cart ships with five product types:

| type_id | type_name | type_handler | type_master_type | allow_add_to_cart |
|---|---|---|---|---|
| 1 | Product - General | `product` | 1 | Y |
| 2 | Product - Music | `product_music` | 1 | Y |
| 3 | Document - General | `document_general` | 3 | N |
| 4 | Document - Product | `document_product` | 3 | Y |
| 5 | Product - Free Shipping | `product_free_shipping` | 1 | Y |

This page uses the Music type as its example, because it is the core type that stores extra data. It is an overview to get you started, not a complete guide; what you need depends on what your product type does.

For the store-owner view of these screens, see [Product Types](/user/admin_pages/catalog/product_types/) and [Product Types ≫ Layout Settings](/user/admin_pages/catalog/product_types_edit_layout/).

## Database tables

### product_types

Each product type is one row in `product_types`:

| Field | Purpose |
|---|---|
| `type_id` | Auto-increment ID. Stored in `products.products_type` and used as the key by the other product-type tables. |
| `type_name` | The name shown in the admin, for example in the product-type drop-down when adding a product. |
| `type_handler` | The lowercase name used to find the type's files (see below). |
| `type_master_type` | Links related types into a group. The Document types use master type `3`, and the `document_categories` sidebox uses it to show only categories that hold document types. |
| `allow_add_to_cart` | `Y` or `N`. `N` makes the type information-only: the storefront shows no add-to-cart or Buy Now button for its products, and the Buy Now action refuses them. Document - General uses `N`. |
| `default_image` | An image that can be uploaded for the type under `Catalog > Product Types`. |
| `date_added`, `last_modified` | Maintained by the code. |

The admin has no button for adding a product type, so create the row with SQL, for example in your plugin's installer. If your site uses a table prefix, add it to the table name.

```sql
INSERT INTO product_types (type_name, type_handler, type_master_type, allow_add_to_cart, default_image, date_added, last_modified)
VALUES ('Product - Portrait', 'product_portrait', 1, 'Y', '', now(), now());
```

Choose the `type_handler` carefully:

- Use lowercase letters and underscores, because it becomes part of directory names, file names and constant names.
- Follow the existing naming pattern: `type_name` Product - Music goes with `type_handler` `product_music`.
- Every type is looked up by its handler, so the handler must be unique.

The admin shows `type_name` as the type's name. To translate it, define a language constant named `PRODUCT_TYPE_NAME_FOR_HANDLER_` followed by the uppercase handler, for example `PRODUCT_TYPE_NAME_FOR_HANDLER_PRODUCT_PORTRAIT`. Since Zen Cart v2.1.0, the admin uses that constant when it exists.

### product_type_layout

`product_type_layout` holds the settings that the `Catalog > Product Types > Edit Layout` screen edits. Its fields match the `configuration` table, plus `product_type_id`, which links each setting to its type:

`configuration_id`, `configuration_title`, `configuration_key`, `configuration_value`, `configuration_description`, `product_type_id`, `sort_order`, `last_modified`, `date_added`, `use_function`, `set_function`

`configuration_key` must be unique across the whole table. Every row is defined as a PHP constant, on both the storefront and the admin, just like a `configuration` setting.

#### Key names

Each type has its own copy of every setting, with the handler in the key:

- Display switches: `SHOW_` + handler + `_INFO_` + field, for example `SHOW_PRODUCT_INFO_MODEL` for `product` and `SHOW_PRODUCT_MUSIC_INFO_MODEL` for `product_music`.
- Defaults: `DEFAULT_` + handler + `_` + field, for example `DEFAULT_PRODUCT_ATTRIBUTES_REQUIRED` and `DEFAULT_PRODUCT_MUSIC_ATTRIBUTES_REQUIRED`.

Not every default is read by handler. The attribute defaults are, in `Catalog > Attributes Controller`. The three defaults for a new product (`TAX_CLASS_ID`, `PRODUCTS_VIRTUAL` and `PRODUCTS_IS_ALWAYS_FREE_SHIPPING`) are read as constants by the add/edit product form. The default `collect_info.php` uses the general type's constants, such as `DEFAULT_PRODUCT_TAX_CLASS_ID`, whatever the product's type. A type's own values take effect only if the type overrides `collect_info.php` and names its own constants, as `product_free_shipping` and `document_product` do (see [Per-type overrides](#per-type-overrides)).

`zen_get_show_product_switch()` builds the key from the product's type handler. It looks for that key in `product_type_layout` first, and then in `configuration`:

```php
// For a product_music product, this reads SHOW_PRODUCT_MUSIC_INFO_MODEL
$flag_show_product_info_model = zen_get_show_product_switch($products_id_current, 'model');
```

The function never falls back to another type's key. If a `product_portrait` product asks for `model` and there is no `SHOW_PRODUCT_PORTRAIT_INFO_MODEL` row, it returns an empty string, and the model is not shown. Code shared by all types uses this function, including the copied `main_template_vars.php` (model, weight, quantity, reviews, additional images and so on), the admin's meta-tags form and the attribute defaults in `Catalog > Attributes Controller`.

#### Settings for a new type

The admin's `Catalog > Product Types` page does not create any layout rows, so a new type starts with none. Give it its own copy of the general type's settings (31 on a fresh v2.2.3 installation) by copying the `product` type's rows and renaming their keys. For a type with handler `product_portrait` and `type_id` 6:

```sql
SET @new_type_id = 6;
INSERT INTO product_type_layout (configuration_title, configuration_key, configuration_value, configuration_description, product_type_id, sort_order, use_function, set_function, date_added)
SELECT configuration_title,
       CASE
           WHEN configuration_key LIKE 'SHOW\_PRODUCT\_INFO\_%' THEN CONCAT('SHOW_PRODUCT_PORTRAIT_INFO_', SUBSTRING(configuration_key, 19))
           ELSE CONCAT('DEFAULT_PRODUCT_PORTRAIT_', SUBSTRING(configuration_key, 17))
       END,
       configuration_value, configuration_description, @new_type_id, sort_order, use_function, set_function, now()
  FROM product_type_layout
 WHERE product_type_id = 1
   AND (configuration_key LIKE 'SHOW\_PRODUCT\_INFO\_%' OR configuration_key LIKE 'DEFAULT\_PRODUCT\_%');
```

The core settings of the `product` type all start with either `SHOW_PRODUCT_INFO_` or `DEFAULT_PRODUCT_`, and the query copies only those. It keeps the rest of each key and inserts the new handler, so `SHOW_PRODUCT_INFO_MODEL` becomes `SHOW_PRODUCT_PORTRAIT_INFO_MODEL`. Run it once only: a second run fails, because the keys must be unique.

Then add any settings of your own. For example, a switch for a portrait's frame:

```sql
INSERT INTO product_type_layout (configuration_title, configuration_key, configuration_value, configuration_description, product_type_id, sort_order, set_function, date_added)
VALUES ('Show Frame', 'SHOW_PRODUCT_PORTRAIT_INFO_FRAME', '1', 'Display the frame on Product Info 0= off 1= on', 6, 20,
'zen_cfg_select_drop_down(array(array(\'id\'=>\'1\', \'text\'=>\'True\'), array(\'id\'=>\'0\', \'text\'=>\'False\')), ', now());
```

```php
$flag_show_product_portrait_info_frame = zen_get_show_product_switch($products_id_current, 'frame');
```

The core Music type's own switches, such as `SHOW_PRODUCT_MUSIC_INFO_RECORD_COMPANY`, are defined the same way in the installer's SQL.

### product_types_to_category

`product_types_to_category` holds the restrictions that store owners set on a category, limiting which product types can be added to it. See [Category product-type restrictions](/user/products/category_product_type_restrict/).

### get_terms_to_filter

`get_terms_to_filter` is not needed for every product type. It registers the `$_GET` parameters that filter sideboxes use to filter product listings, such as the Manufacturers sidebox, or the Music type's Music Genres and Record Companies sideboxes. See [Filter sideboxes](#filter-sideboxes).

| Field | Purpose |
|---|---|
| `get_term_name` | The name of the `$_GET` parameter, for example `music_genre_id`. |
| `get_term_table` | The name of the constant that holds the lookup table's name, for example `TABLE_MUSIC_GENRE`. |
| `get_term_name_field` | The column in that table that holds the display name, for example `music_genre_name`. |

### Your own tables

If your type stores extra data, put it in a table of its own, keyed by `products_id`. The Music type uses `product_music_extra` (`products_id`, `artists_id`, `record_company_id`, `music_genre_id`), along with lookup tables such as `record_company` and `music_genre`.

## Admin code

### One product page for all types

Every product type is edited through `admin/product.php`, whatever its handler. Product listings, copying, moving and deleting are handled by `admin/category_product_listing.php`. Product-type admin pages such as `admin/product_music.php` were removed in Zen Cart v1.5.6, so a product type does not need an admin page of its own.

These pages build each product-type screen and action from a set of module files in `admin/includes/modules/`:

| File | Used for |
|---|---|
| `collect_info.php` | The add/edit product form. |
| `preview_info.php` | Previewing the product before it is saved. |
| `new_product_preview.php` | Preparing the data for that preview. |
| `update_product.php` | Saving the product. |
| `collect_info_metatags.php`, `preview_info_meta_tags.php`, `update_product_meta_tags.php` | The same three steps for the product's meta tags. |
| `copy_product.php`, `copy_product_confirm.php` | Copying (duplicating or linking) a product. |
| `move_product.php`, `move_product_confirm.php` | Moving a product to another category. |
| `delete_product.php`, `delete_product_confirm.php` | Deleting a product. |

### Per-type overrides

Since Zen Cart v2.0.0, a product type's directory `admin/includes/modules/[type_handler]/` is an override directory. When the admin needs one of the files above, `zen_get_admin_module_from_directory()` loads `admin/includes/modules/[type_handler]/[file]` if it exists, and the default `admin/includes/modules/[file]` if it does not. The core function looks only at the file's name, not at what's inside it.

So a new product type needs no admin files at all until it does something different from a general product. Copy only the files you need to change into your type's directory, and change them there.

```text
admin/includes/modules/collect_info.php                    <- default, used by every type
admin/includes/modules/product_music/collect_info.php      <- used only for product_music
```

Plugins work the same way. A plugin that changes how a product type is edited supplies its own copy of the file in that type's directory, for example `admin/includes/modules/product/collect_info.php` for general products. **A plugin should never change the default files in `admin/includes/modules/`.** When core updates a default file, a plugin author should merge those changes into their copy. `admin/includes/modules/HOW_OVERRIDES_WORK_HERE.txt` describes the same rules.

As shipped, the type directories hold only these overrides:

- `product/`: none. General products use the default files.
- `product_free_shipping/` and `document_product/`: `collect_info.php`, which uses that type's own product defaults.
- `product_music/`: `collect_info.php`, which adds the artist, record company and genre fields.
- `document_general/`: `collect_info.php`, `collect_info_metatags.php`, `preview_info.php` and `preview_info_meta_tags.php`.

Before Zen Cart v2.0.0, every type had to have its own copies of `collect_info.php`, `collect_info_metatags.php`, `preview_info.php` and `preview_info_meta_tags.php`. Release v2.0.0 moved the general type's copies up to become the defaults, and removed the other types' copies wherever the default could do their job. When upgrading, compare any of those files that are still on your site with the defaults before you delete them. They may hold your own customizations or a plugin's.

### Saving, copying and deleting extra data with an observer

Avoid overriding `update_product.php`, `copy_product_confirm.php` or `delete_product_confirm.php` just to handle your type's extra table. Instead, write an admin observer that responds to the notifications those processes send. Since Zen Cart v1.5.8, the Music type works this way, in `admin/includes/classes/observers/auto.ProductMusicObserver.php`:

| Notification | Sent by | What the Music observer does |
|---|---|---|
| `NOTIFY_MODULES_UPDATE_PRODUCT_START` | `update_product.php` | Sets `$_POST['manufacturers_id']` to 0, because music products have no manufacturer. |
| `NOTIFY_MODULES_UPDATE_PRODUCT_END` | `update_product.php` | Inserts or updates the product's `product_music_extra` row. |
| `NOTIFY_ADMIN_PRODUCT_COPY_TO_ATTRIBUTES` | `copy_product.php` | Adds a "copy media" checkbox to the copy form. |
| `NOTIFY_MODULES_COPY_TO_CONFIRM_DUPLICATE` | `copy_product_confirm.php` | Copies the `product_music_extra` row, and the media links if asked to. |
| `NOTIFIER_ADMIN_ZEN_REMOVE_PRODUCT` | `zen_remove_product()` | Deletes the product's `product_music_extra` and `media_to_products` rows. |

These notifications are sent for every product, whatever its type. Each of the Music observer's handlers checks that the product is a music product, except the one for `NOTIFIER_ADMIN_ZEN_REMOVE_PRODUCT`: that one deletes any matching `product_music_extra` and `media_to_products` rows without checking the type. In your own observer, decide for each handler whether it needs a type check. Anything that changes data or the admin's forms for a product usually does. The old `admin/includes/modules/product_music/*_unused.php` files are placeholders left over from before this change. They are never loaded.

Moving a product to another category changes only its category link, and its master category if it is moved out of that one, so most product types never need to override `move_product.php` or `move_product_confirm.php`.

## Storefront code

### The product's info page

On the storefront, each product is shown on the page named after its type handler: `[type_handler]_info`. For example, general products use `product_info` and music products use `product_music_info`. Zen Cart builds product links to that page. If a product is requested through a different `*_info` page, its `header_php.php` redirects to the right one.

A new type therefore needs its own page directory, `includes/modules/pages/[type_handler]_info/`. Start by copying the files from `includes/modules/pages/product_info/`:

- `header_php.php`
- `main_template_vars.php`
- `main_template_vars_product_type.php`
- `jscript_main.php`
- `jscript_textarea_counter.js`

Then change, in the copies:

- the page names in the notifications, for example `NOTIFY_HEADER_START_PRODUCT_INFO` becomes `NOTIFY_HEADER_START_PRODUCT_PORTRAIT_INFO`,
- the template file name (`$tpl_page_body`),
- the `SHOW_PRODUCT_INFO_*` constants that the copies use directly, such as `SHOW_PRODUCT_INFO_WEIGHT_ATTRIBUTES` in `main_template_vars.php`, to your type's own constants, such as `SHOW_PRODUCT_PORTRAIT_INFO_WEIGHT_ATTRIBUTES`.

Load your type's extra data in `main_template_vars_product_type.php`, which `main_template_vars.php` includes if it exists. The Music type uses it to read `product_music_extra` and its lookup tables, and to set variables such as `$products_record_company_name`. Add your type's display switches to the list of `zen_get_show_product_switch()` calls in `main_template_vars.php`. The calls copied from `product_info` read your type's own copies of the standard settings, so create those first, as described in [Settings for a new type](#settings-for-a-new-type).

Add a language file for the page, `includes/languages/english/lang.[type_handler]_info.php`, for the page's own text. Core ships one for every product-type page, even where it defines nothing, as `lang.document_general_info.php` does.

Text needed outside the product page goes in an `extra_definitions` file named after the handler, which is loaded on every page:

- `includes/languages/english/extra_definitions/lang.[type_handler].php` for the storefront, for example the Music type's sidebox headings.
- `admin/includes/languages/english/extra_definitions/lang.[type_handler].php` for the admin, for example the Music type's admin menu entries and product-form labels.

### The template

Create the template `tpl_[type_handler]_info_display.php`. Keep core's copy in `includes/templates/template_default/templates/`, and your own template's version in `includes/templates/YOURTEMPLATE/templates/`. The Music type uses `tpl_product_music_info_display.php`.

Use the display flags in the template to decide whether to show each element. The Music type's details template, `tpl_product_music_info_display_details.php`, shows the genre like this:

```php
$display_product_music_genre = ($flag_show_product_music_info_genre === '1' && !empty($products_music_genre_name));
// ...
<?= (($display_product_music_genre === true) ? '<li>' . TEXT_PRODUCT_MUSIC_GENRE . $products_music_genre_name . '</li>' : '') . "\n" ?>
```

## Filter sideboxes

A filter sidebox narrows a product listing by some property, such as the Manufacturers sidebox, or the Music type's Music Genres and Record Companies sideboxes.

The Music Genres sidebox (`includes/modules/sideboxes/music_genres.php`, template `tpl_music_genres_select.php`) submits a form to the `index` page with two values:

- `music_genre_id`: the selected genre.
- `typefilter=music_genre`: which index filter to use.

The `index` page then:

1. Treats the request as a product listing when one of the `$_GET` terms registered in `get_terms_to_filter` is present (`zen_check_url_get_terms()`). The exception is a request that also names a category (`cPath`) holding subcategories but no products of its own: that page lists the subcategories instead.
2. Loads `includes/index_filters/[typefilter]_filter.php`, here `music_genre_filter.php`, to build the listing query. It looks in `includes/index_filters/YOURTEMPLATE/` first, and falls back to `default_filter.php`.
3. Adds the term's name to the breadcrumb, using the table and field registered in `get_terms_to_filter`.

To add a filter for your own type:

- Register its `$_GET` parameter in `get_terms_to_filter`.
- Write a sidebox that sends the parameter and a `typefilter` value.
- Supply the matching `includes/index_filters/[typefilter]_filter.php`.
