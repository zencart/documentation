---
title: Gift Certificates Sent
description: See which gift certificates were emailed, who sent them, and whether they have been redeemed
category: admin_pages
weight: 40
---

If you haven't read [about Gift Certificates](/user/order_total/gift_certificates/) yet, please start there.

**Note:** `Discounts > Gift Certificates sent` is in the admin menu only when the Gift Certificates order total module (`ot_gv`) is installed in `Modules > Order Total`.

This page is a read-only log of gift certificates that were sent by email, newest first. It shows who sent each one, its value and redemption code, and whether it has been redeemed. There are no buttons or actions: to send a new gift certificate, use [Send a Gift Certificate](/user/admin_pages/discounts/send_gift_certificate/).

## What appears here

A gift certificate is listed here when Zen Cart creates a redemption code to send by email. That happens when:

- an admin sends one from [Send a Gift Certificate](/user/admin_pages/discounts/send_gift_certificate/). The sender is shown as `Admin`.
- a customer sends part of their gift certificate balance to someone else from the storefront. The sender is that customer.
- a new customer receives the welcome gift certificate set by [New Signup Gift Voucher Amount](/user/admin_pages/configuration/configuration_gvcoupons/#new_signup_gift_voucher_amount) in `Configuration > GV Coupons`. The sender is shown as `Admin`.

The redemption code and its entry here are created before the email is sent. A recipient who is a customer that has opted out of email (email format `NONE` or `OUT`) is not sent the email, but the gift certificate is still created and listed here, so an entry is not proof the email went out.

A gift certificate that a customer buys in your store does not appear here. Its value goes into the buyer's gift certificate balance, after you release it from the [Gift Certificate Queue](/user/admin_pages/discounts/gift_certificate_queue/) if purchases are queued. It appears here only if the buyer then sends some of that balance to someone.

## The list

| Column | Shows |
|---|---|
| Senders Name | `Admin`, or the name of the customer who sent it. |
| Gift Certificate Value | The amount, in your store's default currency. |
| Redemption Code | The code the recipient uses to claim the gift certificate. |
| Date Sent | The date the email was sent. |
| Date Redeemed | The date the code was redeemed, or _Not Redeemed_. |
| Action | An arrow on the selected row. Click the info icon, or anywhere on a row, to select it. |

The number of rows per page is set by [Admin Search Results Per Page](/user/admin_pages/configuration/configuration_maximumvalues/#admin_search_results_per_page) in `Configuration > Maximum Values`.

## The details box

The box on the right shows the selected gift certificate's internal ID and value as its heading, and then:

- **Senders ID**: `0` for gift certificates sent by the admin or the welcome gift certificate. For one sent by a customer, the customer's account number and email address.
- **Amount Sent**, **Date Sent** and **Redemption Code**
- **Email Addr**: the address the gift certificate was emailed to.

Once the gift certificate has been redeemed, the box also shows:

- **Date Redeemed**
- **IP Address**: the address the code was redeemed from.
- **Customer Id**: the account number and email address of the customer who redeemed it. This can be a different person from the one it was emailed to, because anyone who has the code can redeem it.

Otherwise it shows _Not Redeemed_.

## Redemption

A gift certificate code can be redeemed once, in full. The customer must be logged in, and can redeem it by following the link in the email, by entering the code on the Gift Certificate FAQ page, or by entering it on the checkout payment page. The full value is added to that customer's gift certificate balance, which they can spend at checkout or send on to others.

## Wording

The words _Gift Certificate_ and _Redemption Code_ on this page come from `TEXT_GV_NAME`, `TEXT_GV_NAMES` and `TEXT_GV_REDEEM` in the admin language file `admin/includes/languages/english/lang.gv_name.php`. The same constants make up the page heading and its menu entry.
