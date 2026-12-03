---
title: PCI 
description: What is PCI and how does it affect me?
category: payment
weight: 2
---

Please note: the following article is only opinion, and should not be relied upon as "official". Official PCI DSS information should be obtained from the PCI Security Council directly or from one of their authorized Assessors.

## What is PCI? 

The PCI Data Security Standards (PCI DSS, or sometimes just PCI) are a set of best practices designed to protect cardholder data and prevent fraud.  Any retailer who accepts credit cards must uphold the PCI rules as part of their account agreement.

You can download the full standard from the [PCI Security Standards Council document library](https://www.pcisecuritystandards.org/document_library/) after accepting their license agreement, or you can read a [summary of PCI DSS](https://en.wikipedia.org/wiki/Payment_Card_Industry_Data_Security_Standard) on Wikipedia. 

## What is the current version of PCI DSS? 

PCI DSS v4.0.1 is the current version of the standard.  It was published in June 2024 as a limited revision of v4.0, and it has been the only active version since v4.0 was retired on December 31, 2024.  The requirements that were new in v4.0 became mandatory on March 31, 2025. 

## Am I subject to PCI DSS rules? 

If you accept credit or debit cards, you are subject to PCI rules, even if a third party processes the payments for you.  Using a third party reduces how much of the standard applies to you; it does not remove your responsibility. 

Most small stores show they are compliant by completing a Self-Assessment Questionnaire (SAQ) once a year.  There are several SAQs, and your payment processor will tell you which one applies to you.  The less your site touches card data, the shorter the questionnaire. 

## How do I reduce my exposure to PCI DSS risk? 

As a general rule, the less handling of credit cards your site does, the better.  From least exposure to most: 

- **The customer pays on the processor's site.**  Paying from a PayPal account with [PayPal RESTful](/user/payment/paypal_restful/), for example, happens completely off your site.  (The older [PayPal Express](/user/payment/paypal_express_checkout/) module works the same way, but it is being [retired](/user/payment/retirement/) in favor of PayPal RESTful.)
- **The card fields are on your site, but the card number never reaches your server.**  Modules like [Square WebPay](/user/payment/square/) and [Authorize.net Accept.js](/user/payment/authorizenet_accept/) hand the card details to the processor from the customer's browser and give your store a one-time token instead. 
- **The card number passes through your server.**  Modules like [Authorize.net AIM](/user/payment/authorizenet_aim/) handle and transmit credit card data.  Their use puts your whole store and its hosting in scope, which means the longest questionnaire and usually a PCI compliance scan. 

Since March 31, 2025, the standard also covers the scripts that run on your payment pages (Requirements 6.4.3 and 11.6.1).  A malicious script on your checkout page can steal card details even when the card fields belong to your processor.  If your payment page embeds the processor's form, you are expected to know what every script on that page is for, to have approved it, and to be able to detect changes to it.  Stores that send the customer to the processor's site to pay are not asked to confirm this on their questionnaire.  In practice: remove scripts, trackers and plugins you don't need from your checkout pages, and keep the rest up to date. 

## What is a PCI Compliance Scan? 

A PCI Compliance Scan is a probe of your website that looks for potential issues that could create security vulnerabilities.  The scans are run by an Approved Scanning Vendor (ASV), normally once a quarter.  If your payment processor wants you to do a PCI Scan, they will tell you the specifics they want, and typically refer you to one or two specific services.  

**Be cautious** about unsolicited email from PCI Scan providers telling you your site is not secure and that you need their services.  Call your payment processor and ask them if they are associated with the vendor who emailed you.  Let the requirements of your payment processor guide you.

Even the selected service providers of payment processors are not perfect, and their scans may turn up a [false positive](https://en.wikipedia.org/wiki/False_positives_and_false_negatives) - something that appears to be a problem but is not.  You will need to work with your hoster and your developer to resolve such misunderstandings when they occur. 

## Are there PCI compliant hosters for Zen Cart? 

No hosting company can make your store PCI compliant by itself.  Compliance is shared: the hoster is responsible for the server and network, and you are responsible for your store software, your payment modules and how you run the store. 

Both of the Zen Cart hosting specialists listed on our [Services page](https://www.zen-cart.com/services), [AEIIA](https://www.aeiia.com/) and [MyZenCartHost](https://myzencarthost.com/), are willing to help their clients pass security scans.  

If you host elsewhere, ask the hoster whether they will work with you on scan results, and whether they keep PHP, the web server and TLS at currently supported versions. 

## What are my responsibilities?  

The PCI DSS standards are large, complex and subject to interpretation.  Only a qualified assessor can tell you if you're doing *everything* you need to do.  But some basic requirements can be stated easily: 

- Be sure your software is up to date.  [Upgrading](/user/upgrading/) is part of your responsibility  so that you are running the latest versions of PHP and Zen Cart.  The same goes for your plugins and your template. 
- Don't disable any of the PCI related configuration items provided by Zen Cart.  For example, don't disable [strong password requirements](/user/admin_pages/configuration/all/#padss_strong_password_rules_enforced).  (These settings still carry the name "PA-DSS", an older PCI program for payment software that was retired in 2022.  The settings remain good practice.)
- Don't store credit card numbers in your database.  The old [manual card](/user/payment/why_not_manual/) modules should no longer be used, and any stored card numbers should be deleted.
- Serve your whole store over HTTPS. 
- Give each admin user their own login, and remove logins that are no longer needed. 
- Complete the Self-Assessment Questionnaire and any scans your payment processor asks for, on the schedule they set. 

