# Upgrade notes: v0.1 to v0.2

v0.2 adds nullable email and password_hash columns plus a bio column to users, and creates follows, comments and reactions tables. New registrations also create a zero-balance NXT wallet.

## Existing PostgreSQL database

Back up the database first. Apply this SQL once before starting v0.2 against an existing v0.1 database:

    ALTER TABLE users ADD COLUMN IF NOT EXISTS email VARCHAR(255);
    ALTER TABLE users ADD COLUMN IF NOT EXISTS password_hash VARCHAR(255);
    ALTER TABLE users ADD COLUMN IF NOT EXISTS bio VARCHAR(280) NOT NULL DEFAULT '';

Then start the API in development mode once so SQLAlchemy create_all creates the new tables. For production, do not rely on create_all; convert this change into a reviewed Alembic migration and run migrations as a deployment step.

Existing v0.1 accounts have no password hash or email. They cannot log in until an account recovery/password setup process is implemented.

## Security configuration

Set a unique random JWT_SECRET (at least 32 random bytes) in the deployment secret manager. Never commit real secrets. Use HTTPS, restrict CORS to trusted origins and set ENVIRONMENT=production only after a migration process is in place.
