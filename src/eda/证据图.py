import pandas as pd
import matplotlib.pyplot as plt

# 定义要分析的国家和运动项目
countries = [
    "UnitedStates", "China", "Japan", "Australia", "France", "Netherlands",
    "GreatBritain", "SouthKorea", "Italy", "Germany", "NewZealand", "Canada",
    "Uzbekistan", "Hungary", "Spain", "Sweden", "Kenya", "Norway", "Ireland",
    "Brazil", "Iran", "Ukraine", "Romania", "Georgia", "Belgium"
]

sports = [
    "Aquatics", "Archery", "Athletics", "Badminton", "Baseball and Softball",
    "Basketball", "Basque Pelota", "Boxing", "Breaking", "Canoeing", "Cricket",
    "Croquet", "Cycling", "Equestrian", "Fencing", "Field hockey", "Flag football",
    "Football", "Golf", "Gymnastics", "Handball", "Jeu de Paume", "Judo",
    "Karate", "Lacrosse", "Modern Pentathlon", "Polo", "Rackets", "Roque",
    "Rowing", "Rugby", "Sailing", "Shooting", "Skateboarding", "Sport Climbing",
    "Squash", "Surfing", "Table Tennis", "Taekwondo", "Tennis", "Triathlon",
    "Tug of War", "Volleyball", "Water Motorsports", "Weightlifting", "Wrestling",
    "Skating", "Ice Hockey"
]

# 读取Excel文件
file_path = "all_sports_medals_count.xlsx"
df = pd.read_excel(file_path)

# 确保数据中有必要的列
required_columns = ["Year", "NOC", "Sport", "Medal"]
if not all(col in df.columns for col in required_columns):
    raise ValueError("Excel文件中缺少必要的列: Year, NOC, Sport, Medal")

# 过滤出需要的国家和运动项目
filtered_df = df[
    (df["NOC"].isin(countries)) & (df["Sport"].isin(sports))
]

# 按年份、国家和运动项目聚合数据
pivot_df = pd.pivot_table(
    filtered_df,
    values="Medal",
    index=["Year"],
    columns=["NOC", "Sport"],
    aggfunc="sum",
    fill_value=0
)

# 绘制折线图
for sport in sports:
    plt.figure(figsize=(12, 6))
    for country in countries:
        if (country, sport) in pivot_df.columns:
            plt.plot(
                pivot_df.index,
                pivot_df[(country, sport)],
                label=country
            )
    plt.title(f"Medal Trend for {sport}")
    plt.xlabel("Year")
    plt.ylabel("Number of Medals")
    plt.legend()
    plt.grid(True)
    plt.show()