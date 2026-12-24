---
title: Encapsulated Plugin SQL Installation
description: Using SQL files and installer logic in encapsulated plugins
aliases:
  - /dev/plugins/encapsulated/sql_installation/
weight: 40
layout: docs
---

Plugins might need to create/alter database tables and/or insert/amend data in database tables. 

The plugin installer allows two methods for doing this: 

1. A class-based approach where each database alteration is done with PHP code. This approach also allows for upgrading between versions when you release updates.
2. Using `.sql` files containing just SQL statements. This should only be used in VERY simple scenarios, where upgrades will never be needed.


## SQL Installer Classes

The recommended approach instead of using a plain SQL install file as above, is to use a class based method, by extending ScriptedInstallBase as `/Installer/ScriptedInstaller.php`. See [Installer Classes](/dev/plugins/encapsulated/installer_classes/) for details.
This lets you handle more complex scenarios when creating schemas, seeding the database, or inspecting the store for compatibility with what the plugin needs.

IF YOUR PLUGIN PROVIDES UPGRADES WHICH NEED DATABASE CHANGES, then you MUST use the [Installer Classes](/dev/plugins/encapsulated/installer_classes/), since there is no way to offer plain `.sql` file upgrades.

An example is provided in the `DisplayLogs` plugin (part of Zen Cart core code), in `zc_plugins/DisplayLogs/[version]/Installer/ScriptedInstaller.php`.

Briefly, a class which extends `ScriptedInstallBase` implements any of `executeInstall`, `executeUninstall` and `executeUpgrade`, which run the installation, uninstallation and upgrade logic, respectively. They should return `true` on success, and `false` on failure. To stop an install or upgrade, they must also call `$this->errorContainer->addError($severity=0, $logMessage, $booleanShowLogToUser, $userMessage)`; see [Handling Errors](/dev/plugins/encapsulated/installer_classes/#handling-errors).

While we strongly suggest using only the Installer class and its executeInstall() method, the two approaches can be combined: on install, `install.sql` runs first and then `executeInstall()`.



## Plain SQL Files

An uncommon, but available option, if your database needs are VERY simple and plugin database-updates will NEVER be necessary, you could use just a plain `.sql` file:

Create a plain SQL file called `install.sql` with the SQL statements you need for installation. Be sure to make your installation robust in the face of prior partial or failed installs (e.g. use `IF NOT EXISTS`, `INSERT IGNORE` and so forth). 

```sql
CREATE TABLE IF NOT EXISTS reward_master (
                           rewards_products_id INT( 11 ) NOT NULL AUTO_INCREMENT PRIMARY KEY,
                           scope INT( 1 ) NOT NULL DEFAULT '0',
                           scope_id INT( 11 ) NOT NULL DEFAULT '0',
                           point_ratio DOUBLE( 15, 4 ) NOT NULL DEFAULT '1',
                           bonus_points DOUBLE( 15, 4 ) NULL,
                           redeem_ratio DOUBLE( 15, 4 ) NULL,
                           redeem_points DOUBLE( 15, 4 ) NULL,
                           UNIQUE unique_id ( scope , scope_id ));

INSERT IGNORE INTO reward_master
(rewards_products_id ,scope ,scope_id ,point_ratio ,bonus_points, redeem_ratio, redeem_points)
VALUES (NULL , '0', '0', '1.0000', NULL, 0.01, NULL);
```

Write table names without a prefix, as above. The installer adds the store's `DB_PREFIX` to them.


The sql file should reside in

- `zc_plugins`
    - `PluginName`
        - `v1.0.0`
            - `Installer`
                - `install.sql`
                - `uninstall.sql`


**Warning** With this `install.sql` approach, there is no way to safely roll back any installer SQL if an error occurs.

Note that an uninstall script (called `uninstall.sql`) may be placed in the same folder. 

### Supported SQL Statements

- `DROP TABLE IF EXISTS <table name>;`
- `DROP TABLE <table name>;`
- `CREATE TABLE IF NOT EXISTS <table name> <additional sql>;`
- `CREATE TABLE <table name> <additional sql>;`
- `TRUNCATE TABLE <table name>;`
- `REPLACE INTO <table name> <additional sql>;`
- `INSERT INTO <table name> <additional sql>;`
- `INSERT IGNORE INTO <table name> <additional sql>;`
- `ALTER TABLE <table name> <additional sql>;`
- `RENAME TABLE <table name> TO <table name>;`
- `UPDATE <table name> <additional sql>;`
- `DELETE FROM <table name> <additional sql>;`
- `DROP INDEX <index name> ON <table name>;`
- `CREATE INDEX <index name> ON <table name> <additional sql>;`
- `SELECT <fields> FROM <table name> <additional sql>;`
- `SELECT <fields> FROM <table name> <join type> JOIN <table name> <additional sql>`
  

Where: 
- `<table name>` is the name of the table(s) which may require a suffix adding
- `<additional sql>` is additional valid sql for the statement. **It must not contain any table names that may require prefixing**
- `<index name>` is the name of the index to be created/dropped
- `<join type>` is the type `INNER`, `OUTER`, etc.
  

***Notes***:

For proper parsing of SQL statements, and to correctly support tablenames having a non-blank `DB_PREFIX`, observe the following requirements:

- There must be exactly one space before `<table name>`.
- The statement before the first `<` must be single spaced. (ie: only one space between a `KEYWORD` and a `<table name>`, or `<index name>`)
- There can be multiple `JOIN` statements in a `SELECT`.
- Every statement must end with a semi-colon (`;`) at the end of a statement line.
- If you're using `TO` or `ON ` or `FROM` or `JOIN` statements, put the TO/ON/FROM/INNER/OUTER/JOIN keyword on a new line so the parser can identify that keyword and the following table/index name in order to add the necessary prefixes.
- A statement may span several lines.
- Sub selects are not available.
- Comment lines (`--` or `#`) are not supported. A comment is joined to the statement that follows it, which then fails to parse.
- Backticks are removed from every line, including any inside quoted values.
- The whole file is checked before anything runs. If any statement is not in the list above, or cannot be parsed, none of the file is run and the install stops with an error.
- Once the file is running, it stops at the first statement that fails. Statements before it have already run.
