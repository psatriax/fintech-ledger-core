from dataclasses import dataclass
from decimal import Decimal
from uuid import UUID, uuid4

from src.domain.entities import Account, LedgerEntry, EntryType
from src.domain.exceptions import (
    CurrencyMismatchError,
    invalidAmountError,
    SameAccountTransferError,
)

from src.domain.value_objects import Money

@dataclass(frozen=True)
class TransferReceipt:
    '''Bukti Transfer Kembar : Satu resi Mengikat 1 Debit dan 1 Kredit.'''
    debit_entry: LedgerEntry
    credit_entry: LedgerEntry

def transfer_funds(
        source_account: Account,
        target_account: Account,
        amount: Money,
        description: str = "Transfer Dana",
) -> TransferReceipt:

    #Cegah Transfer Ke Rek sendiri
    if source_account.accound_id == target_account.accound_id:
        raise SameAccountTransferError("Tidak dapat mentransfer dana ke akun yang sama.")

    #Cegah Nominal Nol atau Negatif
    if amount.amount <= Decimal("0"):
        raise invalidAmountError("Nominal transfer harus lebih besar dari 0")

    #cegah beda Mata Uang
    if source_account.balance.currency != amount.currency or target_account.balance.currency != amount.currency:
        raise CurrencyMismatchError("Mata uang transfer tidak sesuai dengan mata uang akun.")

    #nomor resi bersama untuk kedua entri
    transaction_id = uuid4()

    #potong saldo dari akun sumber
    debit_entry = source_account.withdraw(amount, description, transaction_id)

    #tambahkan saldo ke akun tujuan
    credit_entry = target_account.deposit(amount, description, transaction_id)
    return TransferReceipt(debit_entry=debit_entry, credit_entry=credit_entry)
