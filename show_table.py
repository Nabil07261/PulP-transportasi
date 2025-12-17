
import pandas as pd
from transport import gudang, bars, supply, demand, costs

# Membuat DataFrame dengan pandas
df = pd.DataFrame(costs, index=gudang, columns=bars)

print("=" * 50)
print("VISUALISASI TABEL TRANSPORTASI MENGGUNAKAN PANDAS")
print("=" * 50)

print("\n" + "=" * 50)
print("Tabel Transportasi:")
print("=" * 50)
print(df_with_demand)

# Menampilkan informasi tambahan
print("\n" + "=" * 50)
print("Informasi Tabel:")
print("=" * 50)
print(f"Shape: {df.shape}")
print(f"Total Supply: {sum(supply.values())}")
print(f"Total Demand: {sum(demand.values())}")

