"""Internal credit ledger. Amounts are integer units; entries are immutable."""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from backend.app.models import LedgerEntry, LedgerTransaction, Wallet

class InsufficientFunds(ValueError):
    pass

async def transfer(db: AsyncSession, *, sender: Wallet, recipient: Wallet,
                   amount: int, reason: str, idempotency_key: str) -> LedgerTransaction:
    if amount <= 0:
        raise ValueError("amount must be positive")
    existing = await db.scalar(select(LedgerTransaction).where(
        LedgerTransaction.idempotency_key == idempotency_key))
    if existing:
        return existing
    ids = sorted([sender.id, recipient.id])
    rows = (await db.scalars(select(Wallet).where(Wallet.id.in_(ids))
             .order_by(Wallet.id).with_for_update())).all()
    if len(rows) != 2:
        raise ValueError("wallet not found")
    if sender.available < amount:
        raise InsufficientFunds("insufficient available balance")
    if sender.currency != recipient.currency:
        raise ValueError("currency mismatch")
    tx = LedgerTransaction(idempotency_key=idempotency_key, reason=reason)
    db.add(tx)
    await db.flush()
    sender.available -= amount
    recipient.available += amount
    db.add_all([
        LedgerEntry(transaction_id=tx.id, wallet_id=sender.id, amount=-amount, currency=sender.currency),
        LedgerEntry(transaction_id=tx.id, wallet_id=recipient.id, amount=amount, currency=sender.currency),
    ])
    await db.flush()
    return tx
