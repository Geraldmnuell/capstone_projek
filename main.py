from models.domain import (
    User,
    StockAsset,
    BondAsset,
    InvestmentPortfolio,
    TransactionRecord,
)
from models.services import PortfolioService
from storage.persistence import StorageManager
from exceptions.custom_exceptions import PortfolioError


def main() -> None:
    storage = StorageManager("data/app_data.json")
    service = PortfolioService()

    # Inisialisasi User & Aset yang tersedia
    user = User("USR-001", "Mahasiswa Informatika")
    stock_bbca = StockAsset("BBCA", "Bank Central Asia Tbk", 10000.0, 270.0)
    bond_ori = BondAsset("ORI025", "Obligasi Negara Ritel 025", 1000000.0, 6.25)
    available_assets = {"1": stock_bbca, "2": bond_ori}

    # Muat portofolio dari JSON jika sudah ada, atau buat baru
    loaded = storage.load_portfolio()
    if loaded:
        portfolio, current_pin = loaded
        print(f"Data portofolio dimuat dari JSON milik: {portfolio.owner_name}")
    else:
        current_pin = "123456"
        portfolio = InvestmentPortfolio("PRT-001", user.full_name, current_pin)
        storage.save_portfolio(portfolio, current_pin)
        print("Portofolio baru berhasil dibuat (PIN Default: 123456).")

    while True:
        print("=" * 50)
        print("SISTEM MANAJEMEN PORTOFOLIO INVESTASI (OPSI E)")
        print("=" * 50)
        print("1. Lihat Ringkasan Portofolio & Alokasi Aset")
        print("2. Beli Aset Investasi (Saham / Obligasi)")
        print("3. Cek Imbal Hasil (Yield) Aset")
        print("4. Simulasi Bunga Majemuk (Static Method)")
        print("5. Impor Transaksi dari Baris CSV (Class Method)")
        print("6. Simulasi Uji Error / Custom Exception")
        print("0. Simpan & Keluar")
        choice = input("Pilih menu (0-6): ").strip()

        if choice == "1":
            print(f"\nID Portofolio : {portfolio.portfolio_id}")
            print(f"Pemilik       : {portfolio.owner_name}")
            print(f"PIN Keamanan  : {portfolio.security_pin}")
            print(f"Total Nilai   : Rp{portfolio.total_value:,.2f}")
            print("Daftar Alokasi Aset:")
            if not portfolio.allocations:
                print("  - Belum ada aset yang dimiliki.")
            for idx, alloc in enumerate(portfolio.allocations, start=1):
                subtotal = alloc.units * alloc.buy_price
                print(
                    f"  {idx}. {alloc.asset_ticker} | {alloc.units} unit @ Rp{alloc.buy_price:,.2f} "
                    f"(Subtotal: Rp{subtotal:,.2f})"
                )

        elif choice == "2":
            print("\nPilih Aset:")
            print(f"1. [Saham] {stock_bbca.ticker} - {stock_bbca.name} (Rp{stock_bbca.current_price:,.2f})")
            print(f"2. [Obligasi] {bond_ori.ticker} - {bond_ori.name} (Rp{bond_ori.current_price:,.2f})")
            asset_choice = input("Pilihan aset (1/2): ").strip()

            if asset_choice not in available_assets:
                print("[PERINGATAN] Pilihan aset tidak tersedia.")
                continue

            try:
                units = float(input("Masukkan jumlah unit: "))
                pin = input("Masukkan 6 digit PIN keamanan: ").strip()
                tx_id = f"TX-{len(service.transactions) + 1:03d}"

                record = service.buy_asset(
                    tx_id, user, portfolio, available_assets[asset_choice], units, pin
                )
                if record:
                    storage.save_portfolio(portfolio, current_pin)
            except ValueError:
                print("[ERROR] Jumlah unit harus berupa angka!")

        elif choice == "3":
            print("\n--- Perhitungan Imbal Hasil (Polymorphism) ---")
            for asset in available_assets.values():
                print(
                    f"- {asset.ticker} ({asset.__class__.__name__}): "
                    f"Current Yield = {asset.calculate_current_yield():.2f}%"
                )

        elif choice == "4":
            try:
                modal = float(input("\nMasukkan modal awal (Rp): "))
                bunga = float(input("Masukkan estimasi bunga tahunan (%): "))
                tahun = int(input("Masukkan durasi investasi (tahun): "))
                hasil = InvestmentPortfolio.calculate_compound_interest(modal, bunga, tahun)
                print(f"Estimasi nilai akhir setelah {tahun} tahun: Rp{hasil:,.2f}")
            except ValueError:
                print("[ERROR] Masukkan angka yang valid.")

        elif choice == "5":
            sample_csv = "TX-CSV-99,5.0"
            print(f"\nMemproses data CSV mentah: '{sample_csv}'")
            tx_csv = TransactionRecord.from_csv_row(sample_csv, user, portfolio, stock_bbca)
            portfolio.add_allocation(tx_csv.asset.ticker, tx_csv.units, tx_csv.asset.current_price)
            storage.save_portfolio(portfolio, current_pin)
            print(
                f"Berhasil mengimpor transaksi {tx_csv.tx_id}: "
                f"{tx_csv.units} unit {tx_csv.asset.ticker} ditambahkan!"
            )

        elif choice == "6":
            print("\n--- Demo Penanganan Eksepsi ---")
            print("A. Uji PIN salah saat beli aset:")
            service.buy_asset("TX-ERR1", user, portfolio, stock_bbca, 2, "000000")

            print("B. Uji nilai portofolio negatif (Setter Validation):")
            try:
                portfolio.total_value = -50000
            except PortfolioError as e:
                print(f"[TERTANGKAP] {type(e).__name__}: {e}\n")

        elif choice == "0":
            storage.save_portfolio(portfolio, current_pin)
            print("Data tersimpan ke data/app_data.json. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.")


if __name__ == "__main__":
    main()