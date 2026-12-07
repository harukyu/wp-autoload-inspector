# Contributing

Report a reproducible issue with synthetic input, expected behavior, PHP version and relevant WordPress/WooCommerce versions. Never attach real option values, customer data, private product files or credentials.

Keep this project read-only, dependency-free at runtime, bounded, and independently authored. Follow the existing namespaces and escape all admin output. Discuss new behavior in an issue before implementing it.

Development: PHP 7.4+ and Python 3.10+ for packaging. `php -l` checks syntax; `php tests/run.php` checks isolated report behavior; `python3 tools/package.py` builds archives and validates the WordPress.org stable tag. CI also runs a disposable WordPress/MySQL integration check using synthetic options. Document any additional functional or integration validation with its exact scope before claiming compatibility.

Contributions are licensed GPL-2.0-or-later.
