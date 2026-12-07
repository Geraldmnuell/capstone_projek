from models.base import InvestmentAsset
from models.domain import User, InvestmentPortfolio, TransactionRecord
from exceptions.custom_exceptions import (
    PortfolioError,
    InvalidSecurityPinError,
    NegativeAssetValueError,
)


class PortfolioService:
    def __init__(self) -> None:
        self.transactions: list[TransactionRecord] = []

    def buy_asset(
        self,
        tx_id: str,
        user: User,
        portfolio: InvestmentPortfolio,
        asset: InvestmentAsset,
        units: float,
        input_pin: str,
    ) -> TransactionRecord | None:
        """Menjalankan transaksi pembelian aset dengan penanganan eksepsi terpadu."""
        print(f"\n[PROSES] Memulai transaksi {tx_id} untuk aset {asset.ticker}...")
        record = None

        try:
            # 1. Validasi jumlah unit
            if units <= 0:
                raise NegativeAssetValueError("Jumlah unit pembelian harus lebih dari 0.")

            # 2. Validasi PIN keamanan (Enkapsulasi)
            if not portfolio.verify_pin(input_pin):
                raise InvalidSecurityPinError("Verifikasi gagal: PIN keamanan salah!")

            # 3. Eksekusi penambahan aset (Composition) & pencatatan transaksi (Aggregation)
            portfolio.add_allocation(asset.ticker, units, asset.current_price)
            record = TransactionRecord(tx_id, user, portfolio, asset, units)
            self.transactions.append(record)

        except PortfolioError as e:
            print(f"[ERROR BISNIS] Transaksi dibatalkan: {e}")
        except ValueError as e:
            print(f"[ERROR INPUT] Format data tidak valid: {e}")
        else:
            total_cost = units * asset.current_price
            print(f"[SUKSES] Berhasil membeli {units} unit {asset.name} senilai Rp{total_cost:,.2f}")
        finally:
            print("[SELESAI] Sesi pemrosesan transaksi ditutup.\n")

        return record