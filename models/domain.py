from models.base import InvestmentAsset
from exceptions.custom_exceptions import InvalidSecurityPinError, NegativeAssetValueError

class StockAsset(InvestmentAsset):
    def __init__(self, ticker: str, name: str, current_price: float, annual_dividend: float) -> None:
        super().__init__(ticker, name, current_price)
        self.annual_dividend = annual_dividend

    def calculate_current_yield(self) -> float:
        if self.current_price <= 0:
            return 0.0
        return (self.annual_dividend / self.current_price) * 100


class BondAsset(InvestmentAsset):
    def __init__(self, ticker: str, name: str, current_price: float, coupon_rate: float) -> None:
        super().__init__(ticker, name, current_price)
        self.coupon_rate = coupon_rate

    def calculate_current_yield(self) -> float:
        return self.coupon_rate


class AssetAllocation:
    """Komponen internal untuk Composition di dalam InvestmentPortfolio."""
    def __init__(self, asset_ticker: str, units: float, buy_price: float) -> None:
        self.asset_ticker = asset_ticker
        self.units = units
        self.buy_price = buy_price


class InvestmentPortfolio:
    def __init__(self, portfolio_id: str, owner_name: str, security_pin: str) -> None:
        self.portfolio_id = portfolio_id
        self.owner_name = owner_name
        self.__total_value: float = 0.0  # Private attribute
        self.__security_pin: str = ""    # Private attribute
        self.security_pin = security_pin # Memicu validasi setter
        
        # Composition: List objek AssetAllocation dikelola internal oleh Portfolio
        self.allocations: list[AssetAllocation] = []

    @property
    def total_value(self) -> float:
        return self.__total_value

    @total_value.setter
    def total_value(self, value: float) -> None:
        if value < 0:
            raise NegativeAssetValueError("Total nilai portofolio tidak boleh negatif.")
        self.__total_value = value

    @property
    def security_pin(self) -> str:
        return "******"  # Menyembunyikan PIN asli saat diakses

    @security_pin.setter
    def security_pin(self, pin: str) -> None:
        if not (pin.isdigit() and len(pin) == 6):
            raise InvalidSecurityPinError("PIN keamanan harus berupa 6 digit angka.")
        self.__security_pin = pin

    def verify_pin(self, input_pin: str) -> bool:
        return self.__security_pin == input_pin

    def add_allocation(self, ticker: str, units: float, buy_price: float) -> None:
        # Pembuatan objek bagian di dalam metode milik kelas induk (Composition)
        new_alloc = AssetAllocation(ticker, units, buy_price)
        self.allocations.append(new_alloc)
        self.total_value += (units * buy_price)

    @staticmethod
    def calculate_compound_interest(principal: float, annual_rate: float, years: int) -> float:
        """Fungsi utilitas mandiri untuk simulasi bunga majemuk."""
        return principal * ((1 + (annual_rate / 100)) ** years)


class User:
    def __init__(self, user_id: str, full_name: str) -> None:
        self.user_id = user_id
        self.full_name = full_name


class TransactionRecord:
    """Menerapkan Aggregation: menerima referensi objek dari luar."""
    def __init__(self, tx_id: str, user: User, portfolio: InvestmentPortfolio, asset: InvestmentAsset, units: float) -> None:
        self.tx_id = tx_id
        self.user = user
        self.portfolio = portfolio
        self.asset = asset
        self.units = units

    @classmethod
    def from_csv_row(cls, csv_row: str, user: User, portfolio: InvestmentPortfolio, asset: InvestmentAsset) -> "TransactionRecord":
        """Alternative constructor untuk mem-parsing baris CSV: 'TX001,10.5'."""
        parts = csv_row.strip().split(",")
        tx_id = parts[0]
        units = float(parts[1])
        return cls(tx_id, user, portfolio, asset, units)