# Changelog

All notable changes to `scitex-os` are documented here.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

- Release: pushing a version tag `vX.Y.Z` on a commit already promoted to
  main now publishes to PyPI. The tag must be on main and match the package
  version (the build now checks this), and the tests and build must pass
  before the trusted-publishing (OIDC, `pypi` environment) job runs. A
  separate manual dispatch is no longer required; a dispatch from main
  re-runs the release of an existing tag.

### Fixed

- Running the tests no longer writes a `.pth` file into the site-packages of the
  environment. That file stayed there afterwards, and every start of Python printed
  an error where `coverage` was not installed. Child processes are now measured by
  coverage's own setting in `pyproject.toml`.

## [0.1.10] - 2026-12-09

- Add `scitex_os.pid_alive()` for inspecting processes on Windows and POSIX without interrupting them.
- Keep development tooling out of runtime dependencies.

## [0.1.9] - 2026-10-02

- Route host verification and file-move diagnostics through scitex-logging without changing return values.
- Repair release SIF execution with verified images and job-owned temporary paths.
- Run the full native test suite with complete declared test dependencies.


## [0.1.8] - 2026-06-20

- Back-merge `main` into `develop` (release-meta + audit-compliance): adopt
  `scitex-dev` core dependency, the PS-168 secret-exception block, and the
  `GH_PERSONAL_ACCESS_TOKEN` CLA secret.
- Standardize CI/release on the canonical fleet workflow set (scitex-app
  naming): `pytest-matrix-on-ubuntu-py3-11-3-12-3-13.yml`,
  `import-smoke-on-ubuntu-py3-12.yml`,
  `scitex-os-quality-audit-on-ubuntu-latest.yml`,
  `pypi-publish-and-github-release-on-tag.yml`,
  `rtd-sphinx-build-on-ubuntu-latest.yml`,
  `newb-docs-quality-on-ubuntu-latest.yml`, `auto-merge-to-develop.yaml`;
  remove the legacy `ci.yml`/`release.yml` and the consolidated
  `pr-ci.yml`/`release-ci.yml`.
- Preserve the codecov gitconfig-race fix (per-job `HOME` +
  `disable_safe_directory: true`) in the pytest matrix.

## [0.1.7] - 2026-05-26

- Fix PS-121 violation: re-track `_sphinx_html/` in-wheel doc bundle
- Fix Sphinx duplicate-object warnings in API docs
- Fix missing `docs/sphinx/_static/` directory for Sphinx build
- Add `_sphinx_html/**` to package-data in pyproject.toml

## [0.1.2]

- Initial CHANGELOG entry — see git log for prior history.
