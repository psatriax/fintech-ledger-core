from dataclasses import dataclass, field
from decimal import Decimal
from datetime import datetime, timezone
from enum import Enum
from uuid import UUID, uuid4

from src.domain.exceptions import invalidAmountError
from src.domain.value_objects import Money

class EntryType(str,Enum):
    DEBIT = "DEBIT" #UANG KELUAR
    CREDIT = "CREDIT" #UANG MASUK

@dataclass(frozen=True)
class LedgerEntry:
    entry_id: UUID
    account_id: UUID
    entry_type: EntryType
    amount: Money
    description: str
    created_at: datetime
    transaction_id: UUID | None = None
    
@dataclass
class Account:
    accound_id : UUID
    owner_name : str
    balance : Money
    entries : list[LedgerEntry] = field(default_factory=list)

    def deposit( self, amount: Money, description:str ="Top Up", transaction_id: UUID | None = None) -> LedgerEntry:
        if amount.amount <= Decimal("0"):
            raise invalidAmountError("Nominal deposit harus lebih besar dari 0")

        #Menghitung saldo baru setelah deposit
        self.balance = self.balance.add(amount)

        #membuat catatan buku besar yang tidak bisa diubah

        entry = LedgerEntry(
            entry_id = uuid4(),
            account_id = self.accound_id,
            entry_type = EntryType.CREDIT,
            amount = amount,
            description = description,
            created_at = datetime.now(timezone.utc),
            transaction_id = transaction_id
        )
        self.entries.append(entry)
        return entry



#Membuat Method Untuk Widdraw (Penarikan) dari Akun
    def withdraw(self, amount: Money, description:str ="Penarikan", transaction_id: UUID | None = None) -> LedgerEntry:
       
        #jika jumlah penarikan kurang dari atau sama dengan nol, maka akan muncul error
        if amount.amount <= Decimal("0"):
            raise invalidAmountError("Nominal penarikan harus lebih besar dari 0")

        #menghitung saldo baru setelah penarikan
        self.balance = self.balance.subtract(amount)

        #Membuat object LedgerEntry untuk mencatat transaksi penarikan
        entry = LedgerEntry(
            entry_id = uuid4(),
            account_id = self.accound_id,
            entry_type = EntryType.DEBIT,
            amount = amount,
            description = description,
            created_at = datetime.now(timezone.utc),
            transaction_id = transaction_id
        )
        self.entries.append(entry)
        return entry

    
