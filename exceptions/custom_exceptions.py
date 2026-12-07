class PortfolioError(Exception):
    """Base exception untuk aplikasi portofolio investasi."""
    pass

class InvalidSecurityPinError(PortfolioError):
    """Dilemparkan jika PIN keamanan tidak valid atau salah."""
    pass

class NegativeAssetValueError(PortfolioError):
    """Dilemparkan jika nilai aset atau transaksi bernilai negatif."""
    pass

class InsufficientBalanceError(PortfolioError):
    """Dilemparkan jika saldo portofolio tidak mencukupi untuk transaksi."""
    pass