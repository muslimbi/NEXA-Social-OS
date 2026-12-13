# Architecture

## Initial topology
A modular monolith is the deliberate MVP choice. It reduces operational complexity while keeping bounded contexts explicit.

- Web: Next.js App Router + TypeScript.
- API: FastAPI.
- Primary store: PostgreSQL.
- Cache/queues: Redis (reserved for workers).
- Media: S3-compatible object storage integration point.
- Search: PostgreSQL initially; OpenSearch later.
- AI: provider adapter boundary; no vendor key required for local MVP.

## Bounded contexts
identity, social_graph, content, media, feed, recommendation, messaging, communities, pages, creator, wallet, rewards, promotion, marketplace, moderation, notifications, analytics, admin.

## Feed pipeline
1. Candidate retrieval: followed creators, selected topics, public communities, fresh/trending content.
2. Eligibility: privacy, block/mute, safety status, language and category filters.
3. Ranking: user weights + freshness + creator affinity + quality signals.
4. Explanation: reason codes such as FOLLOWED_CREATOR, INTEREST_MATCH and RECENT.
5. Controls: Following and Latest feeds bypass personalized ranking.

## Ledger invariants
- Integer units only; no floating point.
- Ledger entries are immutable.
- Every transaction balances to zero per currency.
- Wallet balance is a projection, never client-authoritative.
- Idempotency key required for every mutation.
- Pending rewards are not spendable until policy checks pass.
- Cash redemption and external exchange are disabled in MVP.

## Scaling path
Start with one API deployment and worker process. Extract media, feed ranking, messaging and notifications only when measured load justifies it. Use an outbox/event pattern before introducing Kafka.
