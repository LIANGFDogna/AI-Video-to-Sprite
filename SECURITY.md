# Security Policy

## Reporting a vulnerability

Please do not publish credentials, private footage, personal data, or exploit details in a public issue.

If GitHub private vulnerability reporting is enabled for this repository, use the repository's **Security → Advisories → Report a vulnerability** flow. Otherwise, contact the maintainer through the GitHub profile linked from this repository and request a private disclosure channel.

## Scope

Security reports are especially relevant to:

- unsafe handling of untrusted project files or media;
- path traversal or unintended file overwrite/delete behavior;
- code execution through imported files or generated project data;
- leakage of local paths, credentials, or user media;
- dependency or packaging issues that materially affect users.

Please include a minimal reproduction and affected commit/version when possible. Do not attach media unless you have permission to share it.
