from decimal import Decimal
from uuid import uuid4
import pytest

from src.domain.entities import Account, EntryType
from src.domain.exceptions import (
    CurrencyMismatchError,
    invalidAmountError,
    InsufficientBalanceError,
)
from src.domain.value_objects import Money


def test_money_prevents_negative_amount():
    with pytest.raises(invalidAmountError):
        Money(Decimal("-1000"), "IDR")


def test_money_prevents_currency_mismatch():
    idr = Money(Decimal("10000"), "IDR")
    usd = Money(Decimal("10"), "USD")
    with pytest.raises(CurrencyMismatchError):
        idr.add(usd)


def test_account_deposit_and_withdraw_flow():
    acc = Account(
        accound_id=uuid4(),
        owner_name="Pandu Satria",
        balance=Money(Decimal("0"), "IDR"),
    )
    acc.deposit(Money(Decimal("100000"), "IDR"), "Setoran Awal")
    acc.withdraw(Money(Decimal("35000"), "IDR"), "Bayar Tagihan")

    assert acc.balance.amount == Decimal("65000")
    assert len(acc.entries) == 2
    assert acc.entries[0].entry_type == EntryType.CREDIT
    assert acc.entries[1].entry_type == EntryType.DEBIT


def test_account_prevents_overdraft():
    acc = Account(
        accound_id=uuid4(),
        owner_name="Pandu Satria",
        balance=Money(Decimal("20000"), "IDR"),
    )
    with pytest.raises(InsufficientBalanceError):
        acc.withdraw(Money(Decimal("50000"), "IDR"), "Tarik Tunai Berlebih")