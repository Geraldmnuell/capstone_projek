from abc import ABC, abstractmethod

class InvestmentAsset(ABC):
    def __init__(self, ticker: str, name: str, current_price: float) -> None:
        self.ticker = ticker
        self.name = name
        self.current_price = current_price

    @abstractmethod
    def calculate_current_yield(self) -> float:
        """Kontrak wajib untuk menghitung persentase imbal hasil aset."""
        pass