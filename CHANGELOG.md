# Changelog

All notable changes to the Hybrid Data Extraction Engine will be documented in this file.

This project intends to follow Semantic Versioning for published releases.

## [Unreleased]

### Added

- Modular static HTML extraction.
- Concurrent asynchronous web extraction.
- REST API extraction with response validation.
- Selenium-based JavaScript-rendered extraction.
- Configurable command-line interface.
- Data validation and price normalization.
- Cross-source deduplication.
- Source attribution for overlapping records.
- CSV, JSON and SQLite exports.
- Transactional SQLite dataset replacement.
- Automatic creation of data and log directories.
- MIT open-source license.
- Contribution guidelines.
- Community code of conduct.
- Security and vulnerability reporting policy.
- System architecture documentation.

### Changed

- Improved static scraper pagination.
- Improved asynchronous request timeouts and retry handling.
- Improved API error handling.
- Improved Selenium browser lifecycle management.
- Updated README with installation instructions, verified execution results and project limitations.

### Fixed

- Incorrect UTF-8 character decoding.
- Duplicate records caused by inconsistent title encoding.
- Missing output and log directories on fresh installations.
- Incorrect indentation in the pipeline entry point.

### Removed

- Tracked environment configuration file.
- Python cache files.
- Generated datasets and logs from the current repository tree.

### Verified

- Successful end-to-end execution with 180 raw records.
- 60 duplicate records removed.
- 120 unique validated records.
- Zero invalid records during the December 30, 2026 test run.
- Successful CSV, JSON and SQLite exports.
