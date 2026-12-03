---
title: PCI 
description: What is PCI and how does it affect me?
category: payment
weight: 2
---

Please note: this article gives an opinion. It is not official. Get official PCI DSS information from the [PCI Security Standards Council](https://www.pcisecuritystandards.org/) or from one of their Qualified Security Assessors (QSAs).

## What is PCI? 

The PCI Data Security Standard (PCI DSS, or just PCI) is a set of requirements for protecting cardholder data and preventing fraud. Your merchant account agreement requires you to follow PCI DSS if you accept credit cards.

You can get the standard and its Self-Assessment Questionnaires from the [PCI SSC Document Library](https://www.pcisecuritystandards.org/document_library/). There is also a [summary of PCI DSS](https://en.wikipedia.org/wiki/Payment_Card_Industry_Data_Security_Standard) on Wikipedia. 

## Which version is current? 

PCI DSS v4.0.1 is the current version. It was published in June 2024, and v4.0 was retired on December 31, 2024. 

Version 4 included a set of "future-dated" requirements. They have been mandatory since March 31, 2025. Requirements that were best practice before that date are now required, and assessors will check them. 

The Council revises the standard from time to time. Check the Document Library for the latest version.

## Am I subject to PCI DSS rules? 

Yes. If you accept credit cards, PCI DSS applies to you, even if your site never sees a card number. What changes is *how much* of the standard applies to you. Your payment processor decides how you show compliance. For most small merchants this is a yearly Self-Assessment Questionnaire (SAQ). Ask your processor which SAQ they expect.

## Which SAQ applies to me? 

The SAQ depends on how your checkout handles card data:

- **SAQ A** - all card data entry happens on the processor's systems. Either the customer is redirected to the processor (like [PayPal Express Checkout](/user/payment/paypal_express_checkout/)), or the card fields are in an iframe served entirely by the processor. This is the smallest questionnaire.
- **SAQ A-EP** - your site doesn't receive card data, but it controls the payment page that does. For example, your page loads the processor's JavaScript, which collects the card and sends it straight to the processor ([Authorize.net Accept.js](/user/payment/authorizenet_accept/) works this way). A compromise of your site could still expose card data, so this questionnaire is much larger.
- **SAQ D** - your server receives, processes or sends card numbers, as with [Authorize.net AIM](/user/payment/authorizenet_aim/). This is the full standard.

Each processor integration is different, and your processor has the final say. Their documentation usually states which SAQ their integration qualifies for.

## Payment page scripts 

The biggest change in v4 for online stores is protection against payment page skimming. This kind of attack (sometimes called "Magecart") injects malicious JavaScript into checkout pages and copies card data as the customer types it. 

Requirements 6.4.3 and 11.6.1 require merchants to:

- keep an inventory of every script on the payment page, with a reason why each one is needed, and authorize each one
- make sure each script hasn't been altered
- detect unauthorized changes to the payment page and its HTTP headers, and get an alert when they happen

SAQ A was revised in early 2025. It no longer lists those two requirements directly. Instead, to be eligible for SAQ A you must confirm that your site is protected against script attacks that could affect the payment process. You can do this through your own controls, or through written confirmation from your payment provider. If you can't confirm it, you may not be eligible for SAQ A.

In practice, for a Zen Cart store this means:

- Keep checkout pages free of scripts you don't need. Tag managers, chat widgets, analytics and marketing pixels on the checkout pages all increase your exposure.
- Treat a [Content Security Policy](/user/security/advanced_topics/) as part of your defense. Test it in report-only mode first.
- Watch your files for unexpected changes. A skimmer added to a template or `jscript_` file is a common sign of a [hacked site](/user/security/hacked/).

## How do I reduce my exposure to PCI DSS risk? 

As a general rule, the less your site handles credit cards, the better.

- Off-site payment like [PayPal Express Checkout](/user/payment/paypal_express_checkout/) keeps card data off your site completely.
- Modules that collect cards with the processor's hosted fields or JavaScript, like [PayPal RESTful](/user/payment/paypal_restful/), [Square](/user/payment/square/) or [Authorize.net Accept.js](/user/payment/authorizenet_accept/), keep card numbers off your server. Your checkout page is still in scope.
- Modules that send card numbers through your server, like [Authorize.net AIM](/user/payment/authorizenet_aim/), put your whole server in scope. Avoid them if you can.  If you must use Authorize, be sure your hoster will work with you to pass their required security scan (our [Certified Hosters](/user/payment/pci/#are-there-pci-compliant-hosters-for-zen-cart) will).

## What is a PCI Compliance Scan? 

A PCI Compliance Scan is an external probe of your website. It looks for issues that could create security vulnerabilities. PCI DSS requires these scans to be done every quarter by an Approved Scanning Vendor (ASV). Under v4, merchants who use SAQ A must also complete them. If your payment processor wants a scan, they will tell you what they need, and usually refer you to one or two specific services.  

**Be cautious** about unsolicited email from PCI Scan providers. They may tell you your site is not secure and that you need their services. Call your payment processor and ask whether they work with the vendor who emailed you. Let your payment processor's requirements guide you. See also [fake solicitations](/user/about_us/fake_solicitations/).

Approved scanning vendors aren't perfect either. Their scans can report a [false positive](https://en.wikipedia.org/wiki/False_positives_and_false_negatives), which looks like a problem but is not one. When that happens, work with your hoster and your developer to resolve it. Many scan findings are about HTTP headers. See [HTTP headers for PCI compliance](/user/security/security_recommendations/#14-http-headers-for-pci-compliance). 

## Are there PCI compliant hosters for Zen Cart? 

No hoster can make your store PCI compliant by itself. Compliance is shared. The hoster is responsible for the server and the network. You are responsible for your Zen Cart software, your payment modules and how you run your store.

Both of our certified hosters, [AEIIA](https://www.aeiia.com/) and [MyZenCartHost](https://myzencarthost.com/), are willing to help their clients pass security scans.  

A hoster who knows Zen Cart can help with the scan findings that are outside your control:

- keeping PHP, the web server and the database at [supported versions](/user/security/software_versions/)
- turning off old TLS versions and weak ciphers
- setting the [HTTP headers for PCI compliance](/user/security/security_recommendations/#14-http-headers-for-pci-compliance)
- telling a real finding from a false positive

If you host somewhere else, ask the hoster these questions before your first scan:

- Will they work with you on scan findings, including changes to the server configuration?
- Do they keep PHP at supported versions, and can you choose the PHP version for your account?
- On shared hosting, is your account isolated from the other accounts on the server?

## What are my responsibilities?  

PCI DSS is large, complex, and open to interpretation. Only a qualified assessor can tell you whether you're doing *everything* you need to do. But some basic requirements are easy to state: 

- Keep your software up to date. You are responsible for [upgrading](/user/upgrading/) so that you run [supported versions](/user/security/software_versions/) of PHP and Zen Cart, and for applying [security patches](/user/security/security_patches/) promptly. 
- Keep your plugins up to date as well. Remove any plugins you don't use.
- Don't disable any of the PCI related configuration items in Zen Cart. For example, don't disable [strong password requirements](/user/admin_pages/configuration/all/#padss_strong_password_rules_enforced).
- Turn on [multi-factor authentication](/user/security/multifactor/) for the admin. PCI DSS v4 requires MFA for administrative access.
- Give each admin user their own login, and remove logins for people who no longer need access.
- Don't store credit card numbers in your database. Stop using the old [manual card](/user/payment/why_not_manual/) modules, and delete any card numbers already stored. See [getting off manual card collection](/user/payment/getting_off_manual/).
- Control which scripts run on your checkout pages, as described above.
