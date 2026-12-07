import json
from pathlib import Path
from models.domain import InvestmentPortfolio, AssetAllocation


class StorageManager:
    def __init__(self, file_path: str = "data/app_data.json") -> None:
        self.file_path = Path(file_path)
        # Memastikan folder data/ otomatis ada jika belum dibuat
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

    def save_portfolio(self, portfolio: InvestmentPortfolio, raw_pin: str) -> None:
        """Menyimpan status objek InvestmentPortfolio ke dalam berkas JSON."""
        data = {
            "portfolio_id": portfolio.portfolio_id,
            "owner_name": portfolio.owner_name,
            "security_pin": raw_pin,
            "total_value": portfolio.total_value,
            "allocations": [
                {
                    "asset_ticker": alloc.asset_ticker,
                    "units": alloc.units,
                    "buy_price": alloc.buy_price,
                }
                for alloc in portfolio.allocations
            ],
        }
        with self.file_path.open("w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    def load_portfolio(self) -> tuple[InvestmentPortfolio, str] | None:
        """Membaca data JSON dan mengembalikan objek InvestmentPortfolio beserta PIN."""
        if not self.file_path.exists():
            return None

        with self.file_path.open("r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                return None
            data = json.loads(content)

        portfolio = InvestmentPortfolio(
            portfolio_id=data["portfolio_id"],
            owner_name=data["owner_name"],
            security_pin=data["security_pin"],
        )
        for item in data.get("allocations", []):
            portfolio.add_allocation(
                ticker=item["asset_ticker"],
                units=item["units"],
                buy_price=item["buy_price"],
            )
        return portfolio, data["security_pin"]