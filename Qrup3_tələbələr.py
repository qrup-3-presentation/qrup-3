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
     df["yekun"] = df["quiz"] + df["davamiyyet"] + df["layihe"] + df["imtahan"]

print(df[["ad", "qrup", "yekun"]])

def herf(bal):
    if bal >= 90:
        return "A"
    elif bal >= 80:
        return "B"
    elif bal >= 70:
        return "C"
    elif bal >= 60:
        return "D"
    elif bal >= 50:
        return "E"
    else:
        return "F"

df["herf"] = df["yekun"].apply(herf)

print(df[["ad", "yekun", "herf"]])

kecen = (df["yekun"] >= 50).sum()
kesilen = (df["yekun"] < 50).sum()

print("Kecen telebeler:", kecen)
print("Kesilen telebeler:", kesilen)

qrup_analiz = df.groupby("qrup")["yekun"].agg(["mean", "max"])
print(qrup_analiz)

top5 = df.sort_values(by="yekun", ascending=False).head(5)

for index, telebe in top5.iterrows():
    print(telebe["ad"], telebe["yekun"], telebe["herf"])

korrelyasiya = df["layihe"].corr(df["imtahan"])
print("Korrelyasiya:", korrelyasiya)
