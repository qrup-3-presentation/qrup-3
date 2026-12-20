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
print("Əvvəl:", df.loc[df["ad"] == "Tural 2", "quiz"].values,
      df.loc[df["ad"] == "Cavid", "davamiyyet"].values)

df.loc[(df["ad"] == "Tural 2") & (df["quiz"] == -3), "quiz"] = 3
df.loc[(df["ad"] == "Cavid") & (df["davamiyyet"] == 40), "davamiyyet"] = 4

print("Sonra:", df.loc[df["ad"] == "Tural 2", "quiz"].values,
      df.loc[df["ad"] == "Cavid", "davamiyyet"].values)

for col, (min_v, max_v) in hedd.items():
    kenar = df[(df[col] < min_v) | (df[col] > max_v)]
    print(f"\n{col} üçün həddən kənar sətir:")
    if kenar.empty:
        print("  yoxdur!")
    else:    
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
fig, ax = plt.subplots(figsize=(6, 3.6))
saylar = df["herf"].value_counts().sort_index()
ax.bar(saylar.index, saylar.values, color="#6D3FD6")
ax.set_title("Tələbələrin hərf qiymətləri üzrə paylanması")
ax.set_xlabel("Qiymət (Hərf)")
ax.set_ylabel("Tələbə sayı")
fig.tight_layout()
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("qrup3_telebeler.csv").drop_duplicates()
df["qrup"] = df["qrup"].str.strip().str.replace(r"\s+", " ", regex=True).str.capitalize()
df = df.dropna(subset=["imtahan"])
df = df[(df["quiz"].between(0, 20)) & (df["davamiyyet"].between(0, 10)) & 
        (df["layihe"].between(0, 20)) & (df["imtahan"].between(0, 50))]
fig, ax = plt.subplots(figsize=(6, 3.6))
ax.scatter(df["layihe"], df["imtahan"], alpha=0.7, color="#2E86C1")
ax.set_title("Layihə balı və imtahan balı arasındakı əlaqə")
ax.set_xlabel("Layihə balı (0–20)")
ax.set_ylabel("İmtahan balı (0–50)")
ax.grid(True, linestyle="--", alpha=0.5)
fig.tight_layout()
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("qrup3_telebeler.csv").drop_duplicates()
df["qrup"] = df["qrup"].str.strip().str.replace(r"\s+", " ", regex=True).str.capitalize()
df = df.dropna(subset=["imtahan"])
df = df[(df["quiz"].between(0, 20)) & (df["davamiyyet"].between(0, 10)) & 
        (df["layihe"].between(0, 20)) & (df["imtahan"].between(0, 50))]
df["yekun"] = df["quiz"] + df["davamiyyet"] + df["layihe"] + df["imtahan"]
fig, ax = plt.subplots(figsize=(6, 3.6))
df.boxplot(column="yekun", by="qrup", ax=ax)
ax.set_title("Qruplar üzrə yekun balların müqayisəsi")
fig.suptitle("")
ax.set_xlabel("Qrup")
ax.set_ylabel("Yekun bal (0–100)")
fig.tight_layout()
plt.show()
