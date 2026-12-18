import pandas as pd
df = pd.read_csv("qrup3_telebeler.csv", encoding="utf-8")

print("Ölçü (sətir, sütun):", df.shape)
print("\nSütun tipləri:\n", df.dtypes)
print("\nBoş dəyərlər:\n", df.isna().sum())
print("\nTəkrar sətirlərin sayı:", df.duplicated().sum())
print("\nStatistika:\n", df.describe())
print("\nQruplar:", df["qrup"].unique())
import pandas as pd
df = pd.read_csv("qrup3_telebeler.csv", encoding="utf-8")
print("Ölçü (sətir, sütun):", df.shape)
print("\nSütun tipləri:\n", df.dtypes)
print("\nBoş dəyərlər:\n", df.isna().sum())
print("\nTəkrar sətirlərin sayı:", df.duplicated().sum())
print("\nStatistika:\n", df.describe())
print("\nQruplar:", df["qrup"].str.strip().str.lower().str.title())
hedd = {
    "quiz": (0, 20),
    "davamiyyet": (0, 10),
    "layihe": (0, 20),
    "imtahan": (0, 50),
}
df = df.drop_duplicates()
for col, (min_v, max_v) in hedd.items():
    kenar = df[(df[col] < min_v) | (df[col] > max_v)]
    print(f"\n{col} üçün həddən kənar sətir:")
    print(kenar[["ad", "qrup", col]] if not kenar.empty else "  Yoxdur!")
