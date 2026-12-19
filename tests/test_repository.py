from decimal import Decimal
from uuid import uuid4
import pytest


from application.repositories import AccountRepository
from src.domain.entities import Account, EntryType
from src.domain.exceptions import (
    AccountNotFoundError)
from src.domain.value_objects import Money
from infrastructure.memory_repositories import InMemoryAccountRepository



def test_in_memory_account_repository():
    repo: AccountRepository = InMemoryAccountRepository()

    # Membuat akun baru
    account_id = uuid4()
    account = Account(
        accound_id=account_id,
        owner_name="Pandu Satria",
        balance=Money(Decimal("100000"), "IDR"),
    )

    # Menyimpan akun ke repository
    repo.save(account)

    # Mengambil akun berdasarkan ID
    retrieved_account = repo.get_by_id(account_id)
    assert retrieved_account.accound_id == account.accound_id
    assert retrieved_account.owner_name == account.owner_name
    assert retrieved_account.balance.amount == account.balance.amount

    # Mengambil semua akun dari repository
    all_accounts = repo.list_all()
    assert len(all_accounts) == 1
    assert all_accounts[0].accound_id == account.accound_id

    # Menguji pengambilan akun yang tidak ada
    non_existent_account_id = uuid4()
    with pytest.raises(AccountNotFoundError):
        repo.get_by_id(non_existent_account_id)

def test_get_missing_account_raises_error():
    repo: AccountRepository = InMemoryAccountRepository()
    non_existent_account_id = uuid4()
    with pytest.raises(AccountNotFoundError):
        repo.get_by_id(non_existent_account_id)

def test_list_all_accounts_empty_repository():
    repo: AccountRepository = InMemoryAccountRepository()
    all_accounts = repo.list_all()
    assert all_accounts == []

    repo.save(pandu := Account(
        accound_id=uuid4(),
        owner_name="Pandu Satria",
        balance=Money(Decimal("100000"), "IDR"),
    ))
    repo.save(budi := Account(
        accound_id=uuid4(),
        owner_name="Budi Santoso",
        balance=Money(Decimal("50000"), "IDR"),
    ))  
    assert len(repo.list_all()) == 2

    #Mutasi Saldo Akun Pandu
    pandu.deposit(Money(Decimal("50000"), "IDR"), "Top Up")
    assert pandu.balance.amount == Decimal("150000")
    repo.save(pandu)

    assert len(repo.list_all()) == 2
    assert repo.get_by_id(pandu.accound_id).balance.amount == Decimal("150000")

def test_in_memory_repository_isolation():
    repo1: AccountRepository = InMemoryAccountRepository()
    repo2: AccountRepository = InMemoryAccountRepository()

    account1 = Account(
        accound_id=uuid4(),
        owner_name="Pandu Satria",
        balance=Money(Decimal("100000"), "IDR"),
    )
    account2 = Account(
        accound_id=uuid4(),
        owner_name="Budi Santoso",
        balance=Money(Decimal("50000"), "IDR"),
    )

    repo1.save(account1)
    repo2.save(account2)

    assert len(repo1.list_all()) == 1
    assert len(repo2.list_all()) == 1

    assert repo1.get_by_id(account1.accound_id).owner_name == "Pandu Satria"
    assert repo2.get_by_id(account2.accound_id).owner_name == "Budi Santoso"
