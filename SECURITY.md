# Security Policy

## Supported Versions

The Hybrid Data Extraction Engine is currently under active development.

Security fixes will be prioritized for the latest version of the main branch.

## Reporting a Vulnerability

Please report security vulnerabilities privately through GitHub's Security tab using the private vulnerability reporting feature.

Do not disclose security vulnerabilities in public GitHub issues.

Include the following information where applicable:

- Description of the vulnerability.
- Affected components.
- Steps to reproduce the issue.
- Potential security impact.
- Suggested mitigation.

The maintainer will review reports and coordinate appropriate fixes based on their severity and available resources.

## Security Practices

- Environment credentials must not be committed.
- Sensitive configuration belongs in local environment files.
- Generated datasets and logs are excluded from version control.
- External HTTP requests should use appropriate timeouts.
- Dependencies should be reviewed for known vulnerabilities.
- Data extraction must respect authorization and website access policies.

## Responsible Disclosure

Please allow reasonable time for investigation and remediation before publicly disclosing confirmed vulnerabilities.

## Maintainer

Abraham Adeboye

GitHub: https://github.com/Abraham24-24
