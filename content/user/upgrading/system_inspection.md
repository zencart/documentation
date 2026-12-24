---
title: System Inspection 
description: Reviewing modifications to your cart
weight: 100 
layout: docs
---

The System Inspection plugin (formerly ModList) looks for indications that 
your cart has been modified.  After installing System Inspection in the 
[Plugin Manager](/user/admin_pages/modules/plugin_manager/), you can run it from Tools > System Inspection.

The output is broken down into sections, as shown below.

## Admin Pages 
![Admin Pages in System Inspection](/images/system_inspection_1.png)

In this image, you can see that the the [Database Backup](https://www.zen-cart.com/plugins/backup-mysql-plugin-vb7) plugin has been installed, but the 
[Orders Exporter](https://www.zen-cart.com/plugins/orders-exporter-vb560) and [Email Archive Manager](https://www.zen-cart.com/plugins/email-archive-manager-vb101) plugins were installed on 
a prior version of the cart and have not been brought forward.  You can 
either install these plugins or run their uninstall procedure to remove 
the database entries. 

## Installed Plugins and New Database Tables 
![Plugins and DB Information in System Inspection](/images/system_inspection_2.png)

Plugins which you have currently installed via the plugin manager and new database tables you have created are shown in this section.   


## New Modules list 
![New Modules in System Inspection](/images/system_inspection_3.png)

Modules (Payment, Shipping and Order Total) which have been installed are shown here. 






