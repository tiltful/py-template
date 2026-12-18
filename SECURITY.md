# Security Policy

Report suspected vulnerabilities privately to **security@tilt.ninja**. Do not report security vulnerabilities in public issues.

Include the affected template version, relevant file or generated configuration, reproduction steps, and potential impact. Never include real bot tokens, API keys, passwords, or other credentials.

Generated project guidance:

- Store secrets in environment variables or a dedicated secret manager.
- Keep `.env` files out of version control.
- Grant only the Discord intents and Telegram permissions a bot actually needs.
- Review generated dependencies and update them regularly.
