# NEXA Social OS

A category-driven social network with user-controlled feeds and a responsible creator economy.

## v0.2 — Social MVP

Adds email/username registration, JWT login, authenticated profile read/update, follow/unfollow, public category-filtered feed, authenticated Following feed, post creation, comments, reactions and an empty NXT wallet provisioned at registration.

The frontend remains a UI prototype using local demo content. The API is an MVP foundation, not a production-ready social network.

## Quick start

1. Copy .env.example to .env.
2. Set JWT_SECRET to a long random secret before exposing the API.
3. Run: docker compose up --build

- Web: http://localhost:3000
- API: http://localhost:8000
- API docs: http://localhost:8000/docs
- Health: http://localhost:8000/health

The API creates missing tables on startup in development mode. Existing v0.1 databases must apply docs/UPGRADE_V0.2.md first.

## Authentication example

Register:
curl -X POST http://localhost:8000/api/v1/auth/register -H "Content-Type: application/json" -d '{"username":"demo_user","email":"demo@example.com","password":"change-this-password","display_name":"Demo User"}'

Login:
curl -X POST http://localhost:8000/api/v1/auth/login -H "Content-Type: application/json" -d '{"email":"demo@example.com","password":"change-this-password"}'

Use the returned access_token as Authorization: Bearer <token> for protected endpoints.

## Key endpoints

| Method | Endpoint | Auth |
|---|---|---|
| POST | /api/v1/auth/register | No |
| POST | /api/v1/auth/login | No |
| GET/PATCH | /api/v1/users/me | Yes |
| POST/DELETE | /api/v1/users/{user_id}/follow | Yes |
| GET | /api/v1/feed?category=Technology | No |
| GET | /api/v1/feed/following | Yes |
| POST | /api/v1/posts | Yes |
| GET/POST | /api/v1/posts/{post_id}/comments | GET public, POST yes |
| PUT/DELETE | /api/v1/posts/{post_id}/reaction | Yes |
| GET | /api/v1/wallet/me | Yes |

## NXT safeguards

NXT is an internal utility-credit prototype, not cryptocurrency or cash. v0.2 creates an empty wallet only. It does not issue rewards, allow transfers, cash-out, trading or purchases. Raw likes, follows and views do not automatically create spendable rewards.

## Production gaps

Before public launch: add Alembic migrations, refresh-token rotation and revocation, email verification/password reset, rate limiting, account-abuse controls, post ownership edit/delete, block/mute/report moderation, privacy settings, API tests, frontend API integration, media storage and monitoring. Configure HTTPS, secrets, trusted CORS origins and production migrations.

See docs/ROADMAP.md, docs/ARCHITECTURE.md, docs/PRODUCT_REQUIREMENTS.md, docs/TOKEN_ECONOMY.md and docs/UPGRADE_V0.2.md.
