from uuid import UUID

from src.domain.entities import Account
from src.domain.exceptions import AccountNotFoundError


class InMemoryAccountRepository:
    """Implementasi penyimpanan akun dalam memori untuk tujuan pengujian dan pengembangan."""

    def __init__(self) -> None:
        self._storage: dict[UUID, Account] = {}

    def save(self, account: Account) -> None:
        """Menyimpan akun ke penyimpanan dalam memori."""
        self._storage[account.accound_id] = account

    def get_by_id(self, account_id: UUID) -> Account:
        """Mengambil akun dari penyimpanan dalam memori berdasarkan ID."""
        account = self._storage.get(account_id)
        if account is None:
            raise AccountNotFoundError(f"Akun dengan ID {account_id} tidak ditemukan.")
        return account
    
    def list_all(self) -> list[Account]:
        """Mengambil semua akun dari penyimpanan dalam memori."""
        return list(self._storage.values())