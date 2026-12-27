---
title: Coupon Admin
description: List, create, email, copy and deactivate discount coupons, and see who has redeemed them
category: admin_pages
weight: 10
---

**Note:** If you don't see _Coupon Admin_ under _Discounts_ in the admin menu, the Discount Coupons order total module is not installed. Go to Admin > Modules > Order Total and install _Discount Coupon_ (`ot_coupon`).

`Discounts > Coupon Admin` (page heading _Discount Coupons_) is the starting point for all discount coupon work. From here you can:

- [create or edit a coupon](/user/admin_pages/discounts/coupon_creation/)
- [restrict a coupon](/user/admin_pages/discounts/coupon_restrictions/) to, or away from, certain categories or products
- email a coupon code to customers
- see who has redeemed a coupon
- copy a coupon, once or many times, and deactivate or restore coupons

Gift certificates are not shown here. They are managed on the other `Discounts` pages: [Gift Certificate Queue](/user/admin_pages/discounts/gift_certificate_queue/), [Send a Gift Certificate](/user/admin_pages/discounts/send_gift_certificate/) and [Gift Certificates Sent](/user/admin_pages/discounts/gift_certificates_sent/).

For an overview of how coupons work for your customers, see [Coupons](/user/order_total/coupons/).

## Controls above the list

- **Status**: show _Active Coupons_ (the default), _Inactive Coupons_ or _All Coupons_.
- **Text Editor**: choose the editor used for the coupon description and for the rich-text part of coupon emails. The choice lasts until you log out, and applies on every admin page that offers an editor.
- **Search**: find coupons by words in their name, description, code or [referrer](/user/order_total/coupons/#coupon-referrers) domain. By default every word must appear; [Default Search Operator](/user/admin_pages/configuration/configuration_mystore/#default_search_operator) in `Configuration > My Store` can change that to any word. You can also type `and` or `or` between words, and put a phrase in double quotes. If nothing matches, the page shows _Discount Coupon not found!_ and returns to the full list.

## The coupon list

| Column | Shows |
|---|---|
| Coupon Name | The coupon's name in your admin language. |
| Coupon Amount | The discount: a percentage, a fixed amount in your default currency, _Free Shipping_, or an amount and _Free Shipping_ together. |
| Coupon Code | The code a customer enters at checkout. |
| Status | `Y` for active, `N` for inactive. |
| Starts | The first date the coupon can be used. |
| Expires | The last date the coupon can be used. |
| Restrictions | `Y` if the coupon has category or product restrictions (click it to open them), otherwise `N`. |
| Action | An arrow on the selected coupon. Click the info icon, or anywhere on a row, to select a coupon. Clicking the selected row again opens it for editing. |

The number of coupons per page is set by [Maximum Discount Coupons Per Page](/user/admin_pages/configuration/configuration_gvcoupons/#maximum_discount_coupons_per_page) in `Configuration > GV Coupons`.

Below the list, **Insert** opens a blank form to [create a new coupon](/user/admin_pages/discounts/coupon_creation/).

## The coupon details box

When a coupon is selected, the box on the right shows its settings: name, amount (and whether it applies per order or per qualifying item), start and end dates, uses per coupon and per customer, valid referrers, whether product or category restrictions apply, the minimum order and what it is calculated from, the dates it was created and last modified, any zone restriction, the limit on the customer's previous orders, and whether it applies to products on sale or special.

![Coupon details box](/images/coupon_admin.png)

Below the settings are these buttons.

### Email

Shown only for active coupons. Opens a form to email the coupon code:

- **Customer**: choose a group of customers (for example _All Customers_ or _All Newsletter Subscribers_; these are the same groups offered on [`Tools > Send Email`](/user/admin_pages/tools/send_email/)) or one customer. Customers whose email format is set to `NONE` are not listed.
- **From**: the sender address, which defaults to your store's _Email Address (sent FROM)_ setting.
- **Subject**: required.
- **Rich-Text Message** (only when HTML email is enabled) and **Message**: your text, which starts as "We're pleased to offer you a Store Coupon".

Click **Preview** to review the email, then **Send Email**. Zen Cart adds the redemption instructions, the coupon code, the dates it is valid between, whether it applies to products on sale or special, whether the discount is per order or per qualifying item, and a link to your store. The coupon description is not included (as of v2.2.3), so put anything the customer needs to know in your message. When it has finished, the page shows how many customers were processed. Customers who have opted out of email (email format `NONE` or `OUT`) are skipped without notice, but are still counted in that total and in the activity log, so the number can be higher than the emails actually sent. Each email is also recorded in [`Admins > Admin Activity Logs`](/user/admin_pages/admins/admin_activity_logs/).

To get a copy of every coupon email, set _Send Copy of Admin Discount Coupon Mail Emails To - Status_ and _Send Copy of Customer Admin Discount Coupon Mail Emails To_ in [`Configuration > Email`](/user/admin_pages/configuration/configuration_email/).

### Edit

Opens the coupon form with the coupon's current settings. See [Coupon Creation](/user/admin_pages/discounts/coupon_creation/) for the fields. Changes are shown for review, and saved when you click **Confirm**.

### Deactivate and Restore

**Deactivate** (shown for active coupons) asks for confirmation, then sets the coupon to inactive. A customer who enters the code is told it is not valid. The coupon is not deleted: its settings and its redemption history are kept, and it is listed under _Inactive Coupons_.

You cannot deactivate the coupon selected as the [New Signup Discount Coupon ID#](/user/admin_pages/configuration/configuration_gvcoupons/#new_signup_discount_coupon_id) in `Configuration > GV Coupons`. Choose a different welcome coupon there first.

**Restore** (shown for inactive coupons) makes the coupon active again. It does not change the start or end dates. Redemptions made before it was deactivated still count toward the uses per coupon and per customer limits, because those limits are counted from the coupon's redemption records, which deactivating and restoring leave alone.

### Restrict

Opens [Coupon Restrictions](/user/admin_pages/discounts/coupon_restrictions/) for this coupon, where you allow or deny categories or products. _Coupon Restrictions_ is not in the admin menu; you reach it from here or from the `Y` in the _Restrictions_ column.

### Report

Lists every redemption of this coupon. A redemption is recorded when an order is placed with the coupon and the coupon reduced the order total. These redemptions are what the uses per coupon and uses per customer limits count.

| Column | Shows |
|---|---|
| Customer ID | The customer's account number. |
| Customer Name | The customer's name. |
| IP Address | The address the order was placed from, as seen by your server. |
| Date Redeemed | The date the order was placed. |
| Order # | The order the coupon was used on. |

The box on the right shows the number of redemptions _In Total_ and _For this Customer_ (the customer on the selected row). The number of rows per page is set by [Maximum Discount Coupon Report Results Per Page](/user/admin_pages/configuration/configuration_gvcoupons/#maximum_discount_coupon_report_results_per_page). **Back** returns to the coupon list.

### Copy

Creates one new coupon from the selected one. Enter the code for the new coupon and click **Save**. If the code is already in use, nothing is copied.

The copy gets all of the original's settings and restrictions. Its name is the original's name with `COPY: ` in front, and it is active. Referrers are not copied, because a referrer domain can belong to only one coupon. The new coupon opens for editing, so you can change its name and dates.

## Multiple Discount Coupons Management

These buttons work on a group of coupons whose codes start with the same text, the _base code_. They are useful when you need many single-use coupons, for example one per customer or one per printed card.

### Copy to Multiple

Shown only for active coupons. Creates many copies of the selected coupon at once. Enter a base code (the selected coupon's code is filled in) and how many coupons to create, then click **Save**.

Each copy gets a code made of the base code followed by random characters (digits and the letters `A` to `F`), and is otherwise copied as described under [Copy](#copy). The random part is normally 7 characters or more. It is shorter when the base code is long, because coupon codes are limited to 32 characters, and if fewer than 4 characters would fit, no coupons are created. If Zen Cart cannot make a unique code that fits the coupon code field, it stops and shows _Warning! Coupon duplication failed_.

### Deactivate Multiple

Shown only for active coupons. Deactivates every active coupon whose code starts with the base code you enter (the selected coupon's code is filled in). The welcome coupon is skipped, and a message lists each coupon that was deactivated.

Check the base code before you confirm. A short base code matches more coupons than you might expect, and if you clear the field, every active coupon except the welcome coupon is deactivated. The characters `%` and `_` in the base code match any characters.

### Multiple Report

Like [Report](#report), but lists redemptions of every coupon whose code starts with the selected coupon's code, with an extra column for the coupon code of each redemption.

### Download Multiple

Opens the _Coupon Export_ page for every coupon whose code starts with the selected coupon's code, active or inactive. Gift certificate codes that start with the same characters are included too. Choose a format:

- **Export as HTML**: shows the coupons as a table on screen.
- **Export to CSV**: for a spreadsheet.

Enter a filename (it must end in `.csv`, `.txt`, `.htm`, `.html` or `.xml`). Leave _Save to file on server?_ unticked to download the file, or tick it to save the file in the admin `backups/` folder. The export has one row per coupon, with its ID, code, amount, type, minimum order, dates, usage limits, zone restriction, status, the other coupon settings, and its name and description. It does not include redemptions.
