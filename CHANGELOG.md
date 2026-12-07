# Changelog

## 0.1.2 — 2026-12-07

- Correct WordPress.org installation instructions to use its current download instead of an older GitHub release.
- Add explicit Max Wellner / Nakaryu GmbH copyright notices to the plugin PHP files.
- Include the previously added SQLite and WordPress/MySQL behavioral checks in the versioned documentation; plugin report behavior is unchanged.
- Reject a mismatched WordPress.org stable tag during package assembly.

## 0.1.1 — 2026-10-07

- Align plugin folder, main file and text domain with Nakaryu branding for WordPress.org.
- Set the WordPress.org contributor to `nakaryu` and document local Plugin Check preparation.
- Normalize the request method before comparison.

## 0.1.0 — 2026-10-07 (developer preview)

- Independent initial implementation by Nakaryu GmbH.
- WordPress admin interface and WP-CLI command.
- English documentation, German quick start and installable plugin ZIP.
- GPL-2.0-or-later source, bounded output and explicit privacy notes.

The 0.1.0 validation scope was PHP syntax and deterministic packaging only. See [current validation notes](docs/VALIDATION.md) for later checks and remaining limits.
