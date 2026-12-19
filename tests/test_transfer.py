from decimal import Decimal
from uuid import uuid4
import pytest

from src.domain.entities import Account, EntryType
from src.domain.exceptions import (
    CurrencyMismatchError,
    InsufficientBalanceError,
    SameAccountTransferError,
)
from src.domain.services import transfer_funds
from src.domain.value_objects import Money


def test_transfer_moves_and_keep_total_balance():
    pandu = Account(
        accound_id=uuid4(),
        owner_name="Pandu Satria",
        balance=Money(Decimal("100000"), "IDR"),
    )
    budi = Account(
        accound_id=uuid4(),
        owner_name="Budi Santoso",
        balance=Money(Decimal("50000"), "IDR"),
    )

    receipt = transfer_funds(
        source_account=pandu,
        target_account=budi,
        amount=Money(Decimal("30000"), "IDR"),
        description="Transfer ke Budi",
    )
    assert pandu.balance.amount == Decimal("70000")
    assert budi.balance.amount == Decimal("80000")
    #Hukum Kekekalan Saldo: Total Saldo Tetap Sama Sebelum dan Sesudah Transfer
    assert pandu.balance.amount + budi.balance.amount == Decimal("150000")
    #bukti transfer harus memiliki entri debit dan kredit yang sesuai
    assert receipt.debit_entry.entry_type == EntryType.DEBIT
    assert receipt.credit_entry.entry_type == EntryType.CREDIT
    assert receipt.debit_entry.amount == receipt.credit_entry.amount
    assert receipt.credit_entry.transaction_id == receipt.debit_entry.transaction_id

    def test_transfer_prevents_same_account_transfer():
        acc = Account(
            accound_id=uuid4(),
            owner_name="Pandu Satria",
            balance=Money(Decimal("100000"), "IDR"),
        )
        with pytest.raises(SameAccountTransferError):
            transfer_funds(
                source_account=acc,
                target_account=acc,
                amount=Money(Decimal("10000"), "IDR"),
                description="Transfer ke akun sendiri",
            )

    def test_transfer_currency_mismatch():
                pandu = Account(
                    accound_id=uuid4(),
                    owner_name="Pandu Satria",
                    balance=Money(Decimal("100000"), "IDR"),
                )
                budi = Account(
                    accound_id=uuid4(),
                    owner_name="Budi Santoso",
                    balance=Money(Decimal("50"), "USD"),
                )
                with pytest.raises(CurrencyMismatchError):
                    transfer_funds(
                        source_account=pandu,
                        target_account=budi,
                        amount=Money(Decimal("10000"), "IDR"),
                        description="Transfer dengan mata uang berbeda",
                    )
    def test_transfer_prevents_overdraft():
        pandu = Account(
            accound_id=uuid4(),
            owner_name="Pandu Satria",
            balance=Money(Decimal("20000"), "IDR"),
        )
        budi = Account(
            accound_id=uuid4(),
            owner_name="Budi Santoso",
            balance=Money(Decimal("50000"), "IDR"),
        )
        with pytest.raises(InsufficientBalanceError):
            transfer_funds(
                source_account=pandu,
                target_account=budi,
                amount=Money(Decimal("30000"), "IDR"),
                description="Transfer melebihi saldo",
            )


            assert pandu.balance.amount == Decimal("20000")
            assert budi.balance.amount == Decimal("50000")