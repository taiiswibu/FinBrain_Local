import pandas as pd
import financedatabase as fd
import os


class DataPipeline:
    def __init__(self):
        self.file_path = "data/finance_data.csv"
        os.makedirs("data", exist_ok=True)

    def fetch_data(self, force_update=False):
        if os.path.exists(self.file_path) and not force_update:
            return pd.read_csv(self.file_path)

        try:
            equities = fd.Equities()
            # Tải dữ liệu US
            df = equities.select(country="United States")
            df = df.reset_index()

            # Chuẩn hóa tên cột để AI không đoán mò
            rename_map = {'symbol': 'ticker', 'short_name': 'name', 'market_cap': 'market_cap'}
            df = df.rename(columns={k: v for k, v in rename_map.items() if k in df.columns})

            # Làm sạch dữ liệu số
            if 'market_cap' in df.columns:
                df['market_cap'] = pd.to_numeric(df['market_cap'], errors='coerce').fillna(0)
                # Lấy 1,500 mã có vốn hóa lớn nhất để đảm bảo chất lượng dữ liệu
                df = df[df['market_cap'] > 0].sort_values(by='market_cap', ascending=False).head(1500)

            df.to_csv(self.file_path, index=False)
            print(f"✅ Đã lưu {len(df)} mã vào cache.")
            return df
        except Exception as e:
            print(f"❌ ETL Error: {e}")
            return None