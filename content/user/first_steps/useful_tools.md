---
title: Basics - Useful Tools 
description: Useful Tools for working with Zen Cart 
category: first_steps
weight: 10
---
Descriptions of these tools can be found at the individual web sites

## PHP, HTML and Text Editors

You need a plain text editor to modify the Zen Cart files.  You cannot use MS Word or other document editors. 
Here are some options. 

### Freeware

*   [VS Code](https://code.visualstudio.com) (Windows, Mac, Linux)
*   [Zed](https://zed.dev) (Windows, Mac, Linux)
*   [Notepad++](https://notepad-plus-plus.org) (Windows)
*   [Sublime Text](https://www.sublimetext.com) (Windows, Mac, Linux)

### Commercial

*   [Sublime Text](https://www.sublimetext.com) (Windows, Mac, Linux) 
*   [PhpStorm](https://www.jetbrains.com/phpstorm/) (Windows, Mac, Linux) **Full-featured IDE**
*   [UltraEdit](https://www.ultraedit.com/) (Windows, Mac, Linux)

## Hash Validation Tools

*   [HashTab](https://implbits.com/products/hashtab/) - Page has a list of free ways to check hash/checksums on each operating system.
*   [Get-FileHash checksum tool](https://docs.microsoft.com/en-ca/powershell/module/microsoft.powershell.utility/get-filehash?view=powershell-7.1)
*   **Terminal (Command-Line):** `shasum -a 256 FILENAME`

## Text-Search Tools

Text search tools are useful for finding the locations of strings you want to change.

### Freeware

*   The Developers Toolkit in your Zen Cart Admin
*   Any of the PHP and Text Editors mentioned above

## Image/Graphic Editors 

### Freeware

*   [GIMP](https://www.gimp.org/) (Win/Mac/Linux)
*   [IrfanView](https://www.irfanview.com/)

### Online Image Editors

*   [GlorifyApp](https://start.glorifyapp.com)
*   [VistaCreate](https://create.vista.com/) 
*   [Canva](https://canva.com)

## File Comparison Utility

File comparison tools allow you to compare older versions of Zen Cart with newer versions, 
or compare a vanilla copy of a file with a copy from a modification or plugin. 
[See a chart of file-compare tools on Wikipedia](https://en.wikipedia.org/wiki/Comparison_of_file_comparison_tools)

### Freeware

*   [WinMerge](https://winmerge.org/) (Windows) ** Offers 3-way comparisons! **
*   [Kdiff3](http://kdiff3.sourceforge.net/) (Unix, Windows, Mac)
*   [Meld](https://meldmerge.org/) (Windows, with Linux and Mac options)
*   [DeltaWalker](https://www.deltawalker.com/) (Windows, Mac, Linux)
  
### Commercial

*   [Araxis Merge](http://www.araxis.com/merge-overview.html) (Windows, Mac) ** Offers 3-way comparisons **
*   [Beyond Compare](http://www.scootersoftware.com/features.php) (Windows and Mac and Linux) ** Offers 3-way comparisons! **
*   [UltraCompare (comes with UltraEdit](https://www.ultraedit.com/) (Windows, Mac, Linux)
*   [DeltaWalker](https://www.deltawalker.com/) (Windows, Mac, Linux) ** paid version offers 3-way comparisons! **

## FTP Tools

FTP stands for "File Transfer Protocol."  You use FTP to connect to your hoster and upload files to your cart. 
An example of transferring a file is provided in [Installing a File](/user/new_user_topics/no_such_file/#installing-a-file). 

Note that whatever tool you select **must have** the ability to do [secure file transfer](/user/first_steps/security/#secure-file-transfer). 

### Freeware

*   [WinSCP](https://winscp.net/) A great Windows-based secure-FTP program. **RECOMMENDED**
*   [FileZilla](https://filezilla-project.org/) (Windows, Mac, Linux) <br>
    **NOTE:** download from the official https://filezilla-project.org link <b>only</b>.  Malware is frequently posted purporting to be Filezilla.<br>
    **NOTE:** do not store passwords in Filezilla; copy/paste from a secure storeage location or type them in each time.  <br>Here's how to turn off password storage: https://filezillapro.com/docs/v3/faq/how-to-disable-password-saving/
*   [CyberDuck FTP](https://www.cyberduck.io) (Windows, Mac)

### Commercial

*   [Transmit](https://www.panic.com/transmit/) (Mac)
*   [Forklift](https://www.binarynights.com/) (Mac)

## File Archiver/Zip/Unzip Utility

The Zen Cart code and plugins come in `.zip` format, so you need a way to handle files like this. 

### Freeware

*   [7-Zip](https://www.7-zip.org/)

### Commercial

*   [BetterZip](https://macitbetter.com) (Mac)
*   [WinRAR](https://www.rarlab.com/) (Windows)
*   [WinZip](https://www.winzip.com/) (Windows, Mac)

## Webpage Validators

### Freeware

*   [CSS Validation Service](https://jigsaw.w3.org/css-validator/)
*   [W3C Markup Validation Service](https://validator.w3.org/)

## Database Manipulation Tools

### Freeware

*   [phpMyAdmin](https://www.phpMyAdmin.net)
*   [TablePlus](https://tableplus.com/) (Windows, Mac, Linux)
*   [SQLyog CE](https://github.com/webyog/sqlyog-community/wiki/Downloads) (Windows)
*   [MySQL Workbench](https://dev.mysql.com/downloads/workbench/) Free tool for analyzing MySQL database queries

### Commercial

*   [Navicat](https://navicat.com) (Windows, Mac, Linux)
*   [SQLyog](https://www.webyog.com/product/sqlyog) (Windows)
*   [Querious](https://www.araelium.com/querious/) (Mac)
*   [JetBrains DataGrip](https://www.jetbrains.com/datagrip/) (Windows, Mac, Linux) (part of phpStorm)

## Local Web Server for Development Environment

### Freeware

*   [XAMPP](https://www.apachefriends.org/) (Windows, Mac, Linux)
*   [Lerd](https://lerd.sh/) (Windows, Mac, Linux)
*   [MAMP](https://www.mamp.info/) (Windows, Mac)
*   [Valet](https://laravel.com/docs/master/valet) (Mac)


