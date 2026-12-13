# NEXA internal credit economy

## Units
- RC (Reward Credits): earned through eligible contributions; non-transferable by default.
- NXT (Utility Credits): purchased or granted under policy and spent on platform utilities.
- Creator earnings: a separate pending/approved liability record. Do not imply cash value.

## Reward principles
Never issue guaranteed rewards for raw likes, follows, views or shares. Use quality signals, account age, trust, originality, dwell/completion, helpfulness and anti-collusion checks. Apply per-user, per-device and per-campaign caps.

## Spending
Potential utility uses: post/video promotion, creator gifts, premium content access, paid communities and AI/media processing. Display clear prices and refund rules before confirmation.

## Ledger
The initial schema uses integer NXT units and paired debit/credit entries. All state changes must run inside one database transaction with row locks and an idempotency key. Never update balances from frontend code.

## Safety boundary
This is a closed-loop prototype. No cash-out, peer-to-peer trading, exchange, public token sale or blockchain integration is enabled. Obtain jurisdiction-specific legal, tax, payments, consumer-protection and AML/KYC advice before introducing transferable or redeemable value.
