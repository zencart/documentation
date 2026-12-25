---
title: Coupon Restrictions 
category: admin_pages
weight: 11
---

_Coupon Restrictions_ is not in the admin menu. To open it, go to [Discounts > Coupon Admin](/user/admin_pages/discounts/coupon_admin/), select the coupon and click **Restrict**, or click the `Y` in the coupon's _Restrictions_ column.

Coupons can be restricted in the following ways:

- not applying to specific products
- only applying to specific products 

### Creating a restriction - Only allow specific products 
First set a restriction on:
Top category DENY

Next, start adding the Categories and/or Products that are ALLOWED.

You can mix the Categories and Products on the restrictions. 

By setting the Top Category to DENY then you will only permit what has been added as an ALLOW to work with the Discount Coupon. 


### Creating a restriction - Allow all products except specified ones 
First set a restriction on:
Top category ALLOW 

Next, start adding the Categories and/or Products that are DENIED. 

You can mix the Categories and Products on the restrictions. 

By setting the Top Category to ALLOW then you will permit any product to work with the Discount Coupon except what has been added as a DENY. 

### Restriction Selection 

You may select items to be restricted in the following ways: 
- all products in a category 
- individual products
- products with a specific manufacturer 

A category restriction added under _Category Restrictions_ is checked at checkout, so it also covers products added to that category later. It applies to products in that category's subcategories too. A product is matched by its master category; linked categories count only when the coupon has a single restriction in total. So with two or more restrictions, a product linked into a denied category can still use the coupon if its master category is elsewhere. If you use linked products, test the coupon with them before you publish it.

When a product has both a product restriction and a category restriction, the product restriction wins. For example, with _All Categories_ set to DENY, a product you ALLOW can use the coupon.

Products whose model number starts with `GIFT` (such as gift certificates) can never be discounted by a coupon.

In the _Product Restrictions_ section, choosing a category or a manufacturer and then _Add All Category Products_ or _Add All Manufacturer Products_ adds a separate restriction for each product that is in that category or made by that manufacturer at that moment. For a category, that means products placed directly in it (including linked products), not products in its subcategories. Products that already have a restriction on this coupon are skipped, so an existing DENY is not turned into an ALLOW. It is not a rule for the category or manufacturer: products added later are not restricted. After adding products, repeat the step or restrict them one by one. _Remove All Category Products_ and _Remove All Manufacturer Products_ remove the restrictions for those products that have the Allow or Deny status you choose.


