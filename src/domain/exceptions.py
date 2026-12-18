class DomainError(Exception):
    """Induk dari Semua Pelanggaran dalam Aturan Bisnis Fintech."""
    pass
class InsufficientBalanceError(DomainError):
    """Muncul ketika operasi diattempt dengan saldo yang tidak mencukupi."""
    pass
class invalidAmountError(DomainError):
    """Muncul ketika jumlah yang dimasukkan tidak valid (misalnya negatif atau nol)."""
    pass
class CurrencyMismatchError(DomainError):
    """Muncul ketika terdapat ketidakcocokan mata uang dalam sebuah transaksi."""
    pass
