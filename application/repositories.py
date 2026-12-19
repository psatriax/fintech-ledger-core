from typing import Protocol, runtime_checkable
from uuid import UUID

from src.domain.entities import Account

@runtime_checkable
class AccountRepository(Protocol):
    """Kontak Penyimpanan Akun"""

    def save(self,account: Account) -> None:
        """Menyimpan akun ke penyimpanan"""
        ...
    def get_by_id(self, account_id: UUID) -> Account:
        """Mengambil akun dari penyimpanan berdasarkan ID"""
        ...
    def list_all(self) -> list[Account]:
        """Mengambil semua akun dari penyimpanan"""
        ...
    