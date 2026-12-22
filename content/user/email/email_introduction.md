---
title: Introduction to Email in Zen Cart 
description: Overview of the email system 
category: email
weight: 1
---

Zen Cart's email infrastructure is largely dependent on the services available to your webserver. This includes internet connection issues, available ports, as well as PHP configuration options and the programs/services running on your server.

## Prerequisites
1. If you are sending email via a 3rd-party service, all you need is the SMTP auth credentials for connecting to that server, and enter them into Admin > Config > Email. Minimum required values are the provider's `hostname`, `port`, `username`, `password`. And you will need to use `SMTPAUTH` as the Transport Method.
    * You must also have an unrestricted connection to the mail service you're using, over the SMTP port they tell you to use. Ensure this is open in your hoster's firewall.
    * You should work with that 3rd-party provider to ensure SPF, DKIM, and DMARC are properly set up for your domain (they know all about that, although it is discussed in multiple places in our docs as well), both to allow your server to send email, but also to protect against spam.

2. Alternatively, if you are going to use your own store's webserver for sending email:
    * Your webserver must have a mail service enabled. For Linux/Unix hosts, this is typically done via sendmail.
    * Your webserver's PHP configuration must allow email connections from PHP.
    * If you are using sendmail options, then the PHP configuration for sendmail functions must be configured properly on the server.
    * You must have an unrestricted connection to the mailserver you're sending through. That includes having the SMTP port open on the server's firewall.
    * Ensure that you have configured [SPF, DKIM, and DMARC](/user/email/advanced_email_troubleshooting/#11-spf-dkim-and-dmarc) for your domain, and that your mailserver's IP address has a valid [PTR (reverse DNS) record](/user/email/advanced_email_troubleshooting/#sending-mail-servers).

## Zen Cart Email Infrastructure Explained

Here's how Zen Cart's email interface works:

1.  _Admin_ and _Store_ both use the same infrastructure.
2.  Zen Cart uses PHPMailer for sending mail.
3.  Wherever an email is sent, it is initiated via `zen_mail()` which is in the `includes/functions/functions_email.php`. This builds the email object according to all your settings in Admin > Config > Email.
    *   transport method: PHP, smtp, sendmail, sendmail-f, smtpauth, etc.
    *   text-only vs HTML formatted
    *   sent to, sendfrom
    *   ... everything from that section, really.
4.  Then it hands the email off to PHPMailer to send it.
    *   If the transport is SMTP/SMTPAUTH, then direct communication with the specified mailserver is initiated. **SMTPAUTH IS THE RECOMMENDED TRANSPORT.**
    *   If the transport is "PHP", then the server's PHP configuration takes over entirely, using whatever PHP has been configured to use in the server's php.ini settings.
    *   If the transport is a sendmail function, then the server attempts to use the sendmail program on your webserver.
5.  If email archiving is enabled, the email is stored to the `email_archive` database table, even if the send attempt failed. (Admin password reset emails are not archived.) Since Zen Cart 2.1.0, the `errorinfo` column of that table records any error returned by the send attempt. Note that if you wish to use email archiving, you probably also want to use the [Email Archive Manager](/user/email/email_archive_manager/). 
6.  If an error occurs, then the error details are logged into the /logs/ folder as "myDEBUG-xxxxxx.log" files.  See [reading a myDEBUG log](/user/troubleshooting/debug_logs/). 

## Diagnosing Problems

1.  change transport methods (ask your host what's best ... they should know how they've configured your server).
    *   **NOTE:** `SMTPAUTH` is least likely to end up getting treated as spam.
2.  change send-from email addresses (Admin > Configuration > Email). This should be an email associated with your server's domain. Preferably not a "free email account" such as Gmail, since your server is *not* a Gmail server and therefore your emails would be seen as spammy impersonation attempts, unless you're using SMTPAUTH properly configured for your account.
    *   MAKE SURE THE ADDRESS IS VALID.
    *   It is recommended to use an email account linked to the same domain name as your store. Attempting to masquerade with a different email address makes your emails prime candidates for being treated as junkmail, and thus not delivered.
3.  change send-to email addresses ... DO NOT TEST USING *ONLY* FREE MAIL SERVICES ... your mail is often dropped to a junkmail black hole.
4.  be sure there are no embedded carriage returns in your send-to email addresses.
5.  check your junkmail settings.
6.  research whether your mailserver or hosting company is blacklisted (you can check [https://mxtoolbox.com/blacklists.aspx](https://mxtoolbox.com/blacklists.aspx) or search online for _smtp blacklist_ for additional resources)
7.  try setting the option for **Emails must send from known domain?** to Yes. This causes the email "sender" address to be more aligned to your own website, and thus less likely to be rejected while processing. This should always be set to Yes nowadays.
8.  try testing with HTML emails OFF, to find out whether something in the HTML version is triggering a spam filter.
9.  check the mailserver logs ... is it complaining about something, either inbound or outbound?
10.  for kicks, get the webserver/mailserver rebooted and dump all the logs ... just maybe something's runamuck in there ...
11.  Try enabling Email Archiving (Admin > Configuration > Email > Email Archiving). Then install the [Email Archive Manager](/user/email/email_archive_manager/) from the Zen Cart Downloads section (in admin tools), and confirm that the emails are actually being sent from Zen Cart. If it's in the archive and there is no matching error in the `/logs/` folder, it was handed off to the mailserver. Once the email leaves Zen Cart, it's at the mercy of your mailserver.
12.  Look at your raw/full email headers. Does the "from" address appear to be a "nobody@xxxxxxx" address? Some hosts block these. The "email must send from known domain" setting is designed to counteract this. The SMTPAUTH setting also helps to work around this.
13.  This is RARE: If using "sendmail" and your "sendmail" path on your webserver is not the default of /usr/sbin/sendmail then you can override the default by adding a definition for it in a new file on your server: /includes/extra_datafiles/email_sendmail_override.php ... create a define for EMAIL_SENDMAIL_PATH and point it to the actual sendmail path for your particular host. This should not be necessary, and usually using "PHP" as transport method will correct it without making this edit.
14.  Also rare: Does your server require 7bit mail encoding instead of the default 8bit? If so, change `8bit` to `7bit` in the define statement in both `includes/extra_configures/email_use_8bit.php` and `YOURADMIN/includes/extra_configures/email_use_8bit.php`. Commenting out the define is not enough, since PHPMailer also defaults to 8bit.

If the email doesn't get to its destination, then usually the problem is a misconfiguration of the MTA or the host is blacklisted somewhere, or ports are blocked or ... well ... the probable causes are for a system administrator to understand.

### More Troubleshooting Ideas 

- [Basic email troubleshooting](/user/email/emails_not_received/)
- [Advanced Email Troubleshooting](/user/email/advanced_email_troubleshooting/)  

### Troubleshooting Questions for your Hosting Company

Have you asked your hosting company what the right configuration is for your server to send mail most appropriately?

As far as Zen Cart is concerned, you have these options. Ask your host what they require:

1.  Mail Transport ... best to use SMTPAUTH, and supply your mailbox credentials in the SMTP settings
2.  Emails must send from known domain ... Yes/No (ie: does the server accept emails that have "from headers" set to external domains, or only its own domains?) Best to set to Yes.
3.  SMTP port to use ... usually 587 (STARTTLS) or 465 (TLS from the start of the connection). Port 25 is meant for server-to-server mail, and many hosts block it.

If your "contact us" emails are not arriving at the desired destinations, try emptying the "contact us pulldown" list. This will force it to use your Store Owner email address and bypass the occasional confusion encountered with properly formatting addresses for the pulldown list.

As mentioned earlier, if the emails are showing in the archive log (assuming you've enabled it), then Zen Cart is generating the message and, unless an error was logged, handing it off to your webserver to send. If it's not being delivered, then either your webserver is dumping it, or the recipient is not getting it, possibly due to frequent spam from your webhost or other reasons. **Perhaps your hosting company will offer you some assistance or at least explain how their servers are configured so that you can determine the right setting for your hosting environment. They know your server better than anyone.**

Ask your host whether your/their mailserver is blacklisted by anyone. If so, try to get the blacklisting removed.

Is your account's SPF record correct? DKIM?  In cPanel you can add SPF and DKIM records using the "Email Deliverability" application.   Work with your hoster if you are unsure about this.

If you manage DNS in cPanel, use **Email Deliverability** to review your SPF and DKIM settings. To check whether a message from your store actually passes SPF and DKIM, send a test email and check the receiving mail server's `Authentication-Results` header.

Do you have a DMARC record? Gmail and Outlook.com (which includes Hotmail) require SPF, DKIM, and DMARC from any domain that sends them more than 5,000 messages a day, and DMARC is a good idea for every store. See [SPF, DKIM and DMARC](/user/email/advanced_email_troubleshooting/#11-spf-dkim-and-dmarc) for examples.

Does the IP address that sends your email have a PTR (reverse DNS) record? [Gmail](https://support.google.com/mail/answer/81126), [Yahoo and AOL](https://senders.yahooinc.com/best-practices/), and [Outlook.com](https://substrate.office.com/ip-domain-management-snds/Postmaster/Policies) all expect one, and may reject your email or treat it as spam without it. The PTR record must point to a hostname, and that hostname must point back to the same IP address. Unlike the other records, a PTR record is normally set by whoever controls the IP address, not in your domain's DNS, so ask your hosting company to check or add it. If you send through a 3rd-party email service, that service takes care of the PTR record for its own servers.

### Showing Your Logo With BIMI

Brand Indicators for Message Identification (BIMI) is an optional DNS record that lets some email programs show your logo next to your messages. It will not fix a delivery problem, so get SPF, DKIM, DMARC, and PTR working first. To use BIMI you need:

*   A DMARC policy of `p=quarantine` or `p=reject`. BIMI does not work with `p=none`, or with a `pct` value below 100.
*   Your logo as an SVG Tiny PS file, at an `https` address. An ordinary SVG file usually has to be converted.
*   For many mailbox providers, a certificate for the logo. Gmail requires either a Verified Mark Certificate (VMC), which needs a registered trademark, or a Common Mark Certificate (CMC), which does not. Yahoo and AOL do not require a certificate, but only show logos on bulk mail from senders with a good reputation.

A BIMI record looks like this. Leave the `a=` value empty if you do not have a certificate:

```
default._bimi.YOURSITE.com. 14400 IN TXT "v=BIMI1; l=https://YOURSITE.com/images/logo.svg; a=https://YOURSITE.com/certificate.pem"
```

See the [BIMI Group implementation guide](https://bimigroup.org/implementation-guide/) and Google's [Set up BIMI](https://knowledge.workspace.google.com/admin/security/set-up-bimi) page for the full requirements.

### Email Treated As Spam?

You might want to register your domain with [Google Postmaster Tools](https://postmaster.google.com/) to let it collect data about emails you send to recipients using Google's email platform, so that it can report to you any issues it detects with emails you're sending to them.

Also see [How do I prevent my email from being treated like spam?](/user/email/spam/).


