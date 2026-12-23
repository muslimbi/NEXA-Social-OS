# Roadmap

## v0.1 — Foundation
- [x] Repository, product requirements and architecture.
- [x] Next.js feed prototype and FastAPI skeleton.
- [x] PostgreSQL/Redis Docker Compose.
- [x] Starter public feed and wallet read model.

## v0.2 — Social API MVP
- [x] Registration and JWT login.
- [x] Authenticated profile read/update.
- [x] Follow/unfollow.
- [x] Category-filtered public feed and Following feed.
- [x] Authenticated post creation, comments and reactions.
- [x] Empty NXT wallet at registration.
- [ ] Alembic migration history and automated API tests.
- [ ] Frontend integration with authenticated API.

## v0.3 — Trust, safety & usable product
- [ ] Email verification, password reset, refresh-token rotation and rate limiting.
- [ ] Edit/delete own posts; block, mute, report and moderation queue.
- [ ] Category preferences, For You ranking and notifications.
- [ ] API integration and PostgreSQL concurrency tests.
- [ ] Real frontend login, profile, feed, composer and interaction flows.

## v0.4 — Creator economy
- [ ] Admin-configurable reward rules, pending credits and daily caps.
- [ ] Fraud signals, moderation-gated rewards and ledger audit tooling.
- [ ] Tips, gifts, paid content and creator analytics.
- [ ] Ledger idempotency, balance and concurrent-spend tests.

## v0.5 — Media & community
- [ ] Stories, short/long video, channels and live streaming.
- [ ] Pages, groups, events, search and recommendations.
- [ ] Object storage, transcoding, CDN and background jobs.

## v1.0 — Scale & compliance
- [ ] Ads, boosts, marketplace and business pages.
- [ ] AI-assisted translation, classification and moderation.
- [ ] Observability, load tests, privacy export/deletion and security review.
- [ ] Legal review before cash-out, token transfer or blockchain.
