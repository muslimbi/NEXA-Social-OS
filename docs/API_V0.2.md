# API reference — v0.2

All routes are under /api/v1. Protected routes require Authorization: Bearer <access_token>.

## Auth
- POST /auth/register — username, email, password, display_name.
- POST /auth/login — email and password; returns access_token and token_type.

## Profile & graph
- GET /users/me
- PATCH /users/me — display_name and bio.
- POST /users/{user_id}/follow
- DELETE /users/{user_id}/follow

## Feed & content
- GET /feed?category=Technology&limit=20 — public latest feed.
- GET /feed/following?category=Technology&limit=20 — authenticated feed.
- POST /posts — body and category.
- GET /posts/{post_id}/comments
- POST /posts/{post_id}/comments — body.
- PUT /posts/{post_id}/reaction — kind: like, love, support or insightful.
- DELETE /posts/{post_id}/reaction

## Wallet
- GET /wallet/me — available and pending NXT balance. No reward or transfer operation is exposed in this release.
