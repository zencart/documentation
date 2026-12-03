---
title: PCI Compliance Statement 
description: What Zen Cart does, and doesn't do, toward your PCI DSS compliance
category: security
weight: 10
---

This page covers the Zen Cart software itself. For an overview of PCI DSS, which version is current, and which Self-Assessment Questionnaire (SAQ) may apply to you, see [PCI](/user/payment/pci/).

## Zen Cart is not "PCI certified" 

No shopping cart software can make your store PCI compliant. PCI DSS compliance applies to *you, the merchant*: your hosting, your configuration, your plugins, your staff, and your business processes. Software can make compliance easier or harder. It cannot give it to you.

Zen Cart was the first open source e-commerce application to be validated (often called "certified") under the PCI Payment Application Data Security Standard (PA-DSS), with version 1.5.4. Later versions are built on that codebase and keep its security features, but no later version was validated.

The PCI Security Standards Council retired PA-DSS on October 28, 2022, and replaced it with the Secure Software Standard. All PA-DSS validations have expired. They are now listed only as "Acceptable Only for Pre-Existing Deployments" on the PCI SSC [Validated Payment Applications](https://www.pcisecuritystandards.org/assessors_and_solutions/payment_applications) page. So no current version of Zen Cart, and no shopping cart, can claim PA-DSS validation for a new store today. Be suspicious of anyone who claims a cart is "PCI certified".

## How Zen Cart supports compliance 

<i>DISCLAIMER: The statements below apply to a store built from unmodified Zen Cart code, using only built-in features and modules in their default configuration. Any customization, template change or plugin makes these statements incomplete, and you will need to answer these questions for your own store.</i>

- **Secure development.** Zen Cart is developed with industry security practices in mind, including the [OWASP](https://owasp.org/) guidance for web applications. Security issues are fixed in new releases and in [security patches](/user/security/security_patches/).
- **SQL injection and input handling.** Database queries use server-side sanitization and parameter binding. Validation is done on the server, not just in the browser.
- **Account enumeration.** The password reset page shows the same message whether or not an account exists for the email address entered.
- **Cookies.** Zen Cart does not store cardholder data in cookies.
- **Admin access.** Zen Cart provides [strong password rules](/user/admin_pages/configuration/all/#padss_strong_password_rules_enforced), password expiry, lockout after failed logins, individual admin accounts with [admin profiles](/user/admin_pages/admins/admin_profiles/), and [multi-factor authentication](/user/security/multifactor/). Leave these turned on.
- **No stored card numbers.** The current built-in payment modules do not store card numbers in your database. The old manual card modules did, and [should not be used](/user/payment/why_not_manual/).

## Payment modules 

The built-in payment modules connect to an external processor. The modern ones keep card numbers off your server, either by redirecting the customer or by using the processor's hosted fields or JavaScript. See [How do I reduce my exposure to PCI DSS risk?](/user/payment/pci/#how-do-i-reduce-my-exposure-to-pci-dss-risk).

Changes you make to these modules, and payment modules from third-party developers, may handle card data differently. You are responsible for checking that whatever you install meets your merchant account's terms.
