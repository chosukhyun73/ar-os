# Security

AR OS files may describe local agent workflows. Treat them as operational metadata.

Do not write secrets to AR OS files:

- API keys
- access tokens
- passwords
- private keys
- credit card data
- full private message bodies
- unnecessary file contents

Connector authors should prefer compact summaries and references.

If you find a security issue in an AR OS connector or example, please open a private report if the host platform supports it, or contact the maintainers without posting secrets publicly.
