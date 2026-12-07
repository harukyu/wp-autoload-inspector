=== Nakaryu Autoload Inspector ===
Contributors: nakaryu
Tags: autoload, performance, options, wp-cli
Requires at least: 6.0
Tested up to: 7.1
Requires PHP: 7.4
Stable tag: 0.1.2
License: GPLv2 or later
License URI: https://www.gnu.org/licenses/gpl-2.0.html

Read-only database byte-size inspection of autoloaded WordPress options.

== Description ==
Developer preview. Tools > Autoload Inspector reports totals and the largest stored sizes without fetching option values. Names are opt-in. No cleanup, telemetry or automatic scans. A report is not a speed benchmark. Plugin Check and basic activation/CLI behavior were checked on an isolated WordPress installation; broader compatibility remains unverified.

== Installation ==
Install from this WordPress.org page, activate on a development installation and open Tools > Autoload Inspector. Requires manage_options. If installing a ZIP manually, use the Download button on this page.

== Changelog ==
= 0.1.2 =
* Correct installation guidance so it points to the current WordPress.org download.
* Add an explicit copyright notice and include the existing source-level MySQL checks in the documented validation scope. Report behavior is unchanged.

= 0.1.1 =
* Directory package naming and official Plugin Check preparation.

= 0.1.0 =
Initial independently implemented developer preview. Syntax and packaging checks only.
