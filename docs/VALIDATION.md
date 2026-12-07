# Validation scope

## Version 0.1.2

The installable package is built from a ten-file allowlist. The builder checks that `project.json`, the plugin header, the report version and the WordPress.org stable tag agree. Its source archive also contains tests and build instructions. Version 0.1.2 changes installation guidance, copyright notices and package validation; the report queries and interface behavior are unchanged.

On 2026-12-07, the package activated on a disposable WordPress 7.1.5 / PHP 8.4.26 installation using SQLite Database Integration 3.1.3. A WP-CLI report returned version 0.1.2 and omitted option names by default. Official Plugin Check 2.2.0 completed in both `update` and `new` modes, with runtime and low-severity checks included, without findings. These are point checks, not a compatibility matrix.

`php tests/run.php` uses an isolated in-memory SQLite options table and a small WordPress database adapter. It checks current-site table selection, filtered autoload states, UTF-8 byte counts, size ordering and limits, default omission and explicit inclusion of option names, empty states, invalid limits and database-error handling. It also checks that report queries are SELECT-only and error suppression is restored. CI runs this test on PHP 7.4, 8.1, 8.3 and 8.5 alongside syntax and deterministic packaging checks.

The `wordpress-mysql` CI job installs disposable WordPress 7.1.4, PHP 8.4 and MySQL 8. It activates the packaged plugin and runs `tests/wordpress-mysql.php` under WP-CLI. Six synthetic options cover four autoload states, two excluded states, multibyte stored bytes, opt-in names, a runtime state filter and cleanup. The test refuses to run outside a local `localhost` WordPress installation.

These checks do not prove admin capability/nonce handling, browser rendering, multisite operation, MariaDB behavior or production performance. Two live queries are not a snapshot. Minimum WordPress/PHP versions are implementation targets; the full matrix remains unverified.

## Earlier release

The WordPress.org 0.1.1 ZIP was compared file by file with its local package on 2026-10-26; all ten allowlisted plugin files matched. Before that publication, official Plugin Check 2.1.0, activation and a basic WP-CLI report passed on an isolated WordPress 7.1.3 / PHP 8.5.5 installation with SQLite Database Integration 3.0.2.
