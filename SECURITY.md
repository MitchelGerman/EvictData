# Security Policy

## Reporting a vulnerability

Do not disclose suspected vulnerabilities in a public GitHub issue.

Email `security@evictionmanagement.com` with:

1. A description of the issue
2. Steps to reproduce it
3. Potential impact
4. Suggested remediation
5. Whether you want public credit

The current repository does not publish an independently verified response SLA. Reporters should not assume a fix or response date until the maintainer confirms it.

## Implementation status

EvictData is a demonstration project. The following controls should be treated as implemented only where verified in code or configuration:

- Flask secret and JWT values can be supplied through environment variables in some application entrypoints.
- Password hashing helpers are present in the SQLAlchemy user model.
- Flask-WTF forms and route-level login checks are present in partial full-mode code.
- Stripe API keys are read from environment variables in the integrated applications.
- `.env` is ignored by Git.

The repository does not yet provide verified evidence for:

- Encryption of stored user or eviction data
- HTTPS termination
- Production CSRF coverage across every route
- PCI compliance
- Email verification
- Password-reset token validation
- Profile picture processing
- A complete production database migration

Password reset, email verification, and JWT TODOs are present in the partial full-mode route code. Do not describe those flows as complete.

## Deployment guidance

- Use HTTPS at a production reverse proxy.
- Set a strong unique `SECRET_KEY` and `JWT_SECRET_KEY`.
- Use test Stripe keys locally and restricted production credentials only for a reviewed deployment.
- Keep database credentials out of source control.
- Restrict database, storage, and administrative access.
- Keep dependencies and the application under active review.
- Back up any real data and restrict access according to applicable law.
- Do not serve the demonstration with Flask's debug server in production.

## Sensitive data

Eviction records can contain names, addresses, financial records, and court information. Use synthetic data in demonstrations and test environments. Before handling real records, establish a privacy and legal-compliance review appropriate to the deployment jurisdiction.

## Compliance

This project does not itself establish legal or regulatory compliance. Operators are responsible for applicable privacy, security, court-record, and eviction-law requirements.
