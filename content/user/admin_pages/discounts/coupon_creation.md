---
title: Coupon Creation 
category: admin_pages
weight: 10
---

To create a new coupon, go to [Discounts > Coupon Admin](/user/admin_pages/discounts/coupon_admin/), click **Insert** and fill in these fields. The same form opens when you click **Edit** for an existing coupon. Click **Preview** to review the coupon, then **Confirm** to save it.

<table>

<tbody>

<tr>

<th>Field Name</th>

<th>Description</th>

</tr>

<tr>

<td>Coupon Name</td>

<td>A short name for the coupon.</td>

</tr>

<tr>

<td>Coupon Description </td>

<td>A description of the coupon for the customer.</td>

</tr>

<tr>

<td>Coupon Amount</td>

<td>The value of the discount for the coupon, either fixed or add a % on the end for a percentage discount. Percentages above 100% are saved as 100%. For a fixed amount, choose <em>Per Order</em> to take the amount off once, or <em>Per Qualifying Item</em> to multiply it by the quantity of qualifying items in the cart (the discount never exceeds the order total). This choice does not affect percentage coupons.</td>

</tr>

<tr>

<td>Coupon Minimum Order</td>

<td>The minimum order value before the coupon is valid.</td>

</tr>

<tr>

<td>Coupon Minimum Calculated From <sup>1</sup> </td>

<td>What counts toward the Coupon Minimum Order. <em>Allowed Products</em> counts the products the coupon can discount (products its restrictions allow, and products on sale or special only if the coupon is valid for them). It also counts shipping when <em>Include Shipping</em> is on in <code>Modules > Order Total > Discount Coupon</code> (the default), and tax when your store displays prices with tax. This is also the amount a percentage coupon is taken from. <em>All Products</em> counts every product in the cart, but not shipping. Tax on products the coupon can discount is left out, but tax on products it cannot discount is still counted (as is tax on shipping when Include Shipping is off), so the amount compared can be a little higher than the products' prices: with 10% tax, $10 of products the coupon can discount and $90 it cannot, the amount is $109, not $100. For example, with Include Shipping off, a $100 minimum, a $90 product the coupon cannot discount and a $10 product it can, the minimum is met under <em>All Products</em> but not under <em>Allowed Products</em>, and the discount applies only to the $10 product. With Include Shipping on and $8 shipping, the amount under <em>Allowed Products</em> is $18. Either way, the cart must contain at least one product the coupon can discount.</td>

</tr>

<tr>

<td>Free Shipping</td>

<td>The coupon gives free shipping on an order, as well as any Coupon Amount. Leave the amount at 0 for a free-shipping-only coupon. The minimum order value still applies.</td>

</tr>

<tr>

<td>Coupon valid for sales and specials</td>

<td>Whether products on sale or special are discounted. If not allowed, they are not discounted. Whether they still count toward the Coupon Minimum Order depends on Coupon Minimum Calculated From.</td>

</tr>

<tr>

<td>Coupon Code</td>

<td>You can enter your own code here, or leave blank for an auto generated one.</td>

</tr>

<tr>

<td>Uses per Coupon</td>

<td>The maximum number of times the coupon can be used, leave blank if you want no limit.</td>

</tr>

<tr>

<td>Uses per Customer</td>

<td>Number of times a user can use the coupon, leave blank for no limit. New coupons start with 1.</td>

</tr>

<tr>

<td>Valid Referrers</td>

<td>Domains that apply the coupon automatically when a visitor arrives from them, one per row. A domain can belong to only one coupon. See <a href="/user/order_total/coupons/#coupon-referrers">Coupon Referrers</a>.</td>

</tr>

<tr>

<td>Start Date</td>

<td>The first day the coupon can be used.</td>

</tr>

<tr>

<td>End Date</td>

<td>The last day the coupon can be used; it stops working the day after. Both dates are checked against your server's date.</td>

</tr>

<tr>

<td>Coupon Zone Restrictions <sup>1</sup></td>

<td>Only allow the coupon for addresses in the specified zone. A coupon that gives free shipping is checked against the delivery address; other coupons are checked against the billing address.</td>

</tr>
<tr>

<td>Customer previous orders less than <sup>1</sup></td>

<td>Leave blank or enter 0 for no limit: any customer can use the coupon. Zero does not mean new customers only. Otherwise, only allow this coupon for customers who have placed no more than the specified number of orders. Every earlier order counts, whatever its status, including cancelled orders. Despite the field's label, a customer whose number of previous orders equals the limit can still use the coupon: with a limit of 1, a customer with one previous order qualifies.</td>

</tr>

</tbody>

</table>

<sup>1</sup> : These options have been available since Zen Cart 1.5.6. 

For more information, see the [coupons FAQ](/user/order_total/coupons/). 

