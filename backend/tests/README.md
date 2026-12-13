# Backend validation

The CI workflow currently runs Python bytecode compilation and a Next.js production build.

Before enabling user accounts or any token movement, add:
- API tests for validation, authorization and privacy visibility.
- Ledger tests for atomicity, idempotency, balanced entries and concurrent spends.
- Abuse tests for reward caps, suspicious engagement and replay attempts.
- Integration tests against PostgreSQL (not SQLite) for row-lock behavior.
