"""
Visualisasi Tabel Transportasi menggunakan Pandas
File ini menampilkan tabel biaya transportasi dalam format DataFrame pandas
Data diimport langsung dari transport.py
"""

import pandas as pd
from transport import gudang, bars, supply, demand, costs

# Membuat DataFrame dengan pandas
df = pd.DataFrame(costs, index=gudang, columns=bars)

print("=" * 50)
print("VISUALISASI TABEL TRANSPORTASI MENGGUNAKAN PANDAS")
print("=" * 50)
print("\nTabel Biaya Transportasi:")
print(df)

# Menambahkan kolom Supply
df['Supply'] = [supply[g] for g in gudang]

# Menambahkan baris Demand
demand_row = pd.DataFrame([demand], index=['Demand'])
demand_row['Supply'] = [sum(demand.values())]
df_with_demand = pd.concat([df, demand_row])

print("\n" + "=" * 50)
print("Tabel dengan Supply dan Demand:")
print("=" * 50)
print(df_with_demand)

# Menampilkan informasi tambahan
print("\n" + "=" * 50)
print("Informasi Tabel:")
print("=" * 50)
print(f"Shape: {df.shape}")
print(f"Total Supply: {sum(supply.values())}")
print(f"Total Demand: {sum(demand.values())}")

