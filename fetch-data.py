from pathlib import Path
from vnstock import Vnstock

###################TICKER TO CHOOSE FROM#################
ticker = "HPG"
#########################################################

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

file_path = DATA_DIR / f"gia_lich_su_{ticker}_1W.parquet"

stock = Vnstock().stock(symbol=ticker, source="VCI")
df = stock.quote.history(
    start="2000-01-01",
    end="2025-12-31",
    interval="1W"
)

df.to_parquet(file_path, index=False)
print(f"Saved to: {file_path}")
