from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from src.domain.exceptions import CurrencyMismatchError, invalidAmountError, InsufficientBalanceError

@dataclass(frozen=True)
class Money:
    amount: Decimal
    currency : str ="IDR"

    def __post_init__(self):
        #Fungsi untuk Memastikan Amount dalam bentuk Desimal
        if not isinstance(self.amount, Decimal):
            object.__setattr__(self, 'amount', Decimal(str(self.amount)))
        #Tolak Jika Nominal Kurang Dari atau Sama Dengan Nol
        if self.amount < Decimal('0'):
            raise invalidAmountError(f"Jumlah uang harus lebih besar dari nol. Diberikan: {self.amount}")
        #Patikan Huruf Mata uang Selalu huruf Kapital 3 Karakter
        if len(self.currency) != 3 or not self.currency.isalpha():
            raise invalidAmountError(f"Mata uang harus berupa 3 huruf kapital (Contoh: IDR,USD). Diberikan: {self.currency}")
        object.__setattr__(self, 'currency', self.currency.upper())

    def add(self, other:Money) -> Money:
        if self.currency != other.currency:
            raise CurrencyMismatchError(f"Tidak dapat menambahkan uang dengan mata uang berbeda: {self.currency} dan {other.currency}")
        return Money(self.amount + other.amount, self.currency)

    def subtract(self, other:Money) -> Money:
        if self.currency != other.currency:
            raise CurrencyMismatchError(f"Tidak dapat mengurangi uang dengan mata uang berbeda: {self.currency} dan {other.currency}")
        if self.amount < other.amount:
            raise InsufficientBalanceError(f"Saldo tidak mencukupi untuk mengurangi {other.amount} {other.currency} dari {self.amount} {self.currency}")
        return Money(self.amount - other.amount, self.currency)



