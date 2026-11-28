import pandas as pd
import chardet

# 定义所有体育项目列表
sports = [
    "Aquatics", "Archery", "Athletics", "Badminton", "Baseball and Softball", "Basketball",
    "Basque Pelota", "Boxing", "Breaking", "Canoeing", "Cricket", "Croquet", "Cycling",
    "Equestrian", "Fencing", "Field hockey", "Flag football", "Football", "Golf", "Gymnastics",
    "Handball", "Jeu de Paume", "Judo", "Karate", "Lacrosse", "Modern Pentathlon", "Polo",
    "Rackets", "Roque", "Rowing", "Rugby", "Sailing", "Shooting", "Skateboarding",
    "Sport Climbing", "Squash", "Surfing", "Table Tennis", "Taekwondo", "Tennis",
    "Triathlon", "Tug of War", "Volleyball", "Water Motorsports", "Weightlifting",
    "Wrestling", "Skating", "Ice Hockey"
]


# 检测文件编码
def detect_encoding(file_path):
    with open(file_path, 'rb') as f:
        result = chardet.detect(f.read())
        return result['encoding']


# 示例文件路径
file_path = ('summerOly_athletes.csv')  # 替换为你的新文件路径

# 检测文件编码
encoding = detect_encoding(file_path)
print(f"检测到文件编码为: {encoding}")

# 使用检测到的编码读取文件
df = pd.read_csv(file_path, encoding=encoding)

# 打印 DataFrame 的列名，确认列名是否正确
print(df.columns)

# 初始化一个空字典，用于存储每个项目的统计结果
results = {}

# 遍历每个体育项目，进行统计
for sport in sports:
    # 筛选当前体育项目的数据
    sport_data = df[df['Sport'] == sport]  # 确保列名正确，假设列名是 'Sport'

    # 如果当前项目没有数据，跳过
    if sport_data.empty:
        print(f"没有找到 {sport} 的数据，跳过...")
        continue

    # 检查是否获得奖牌
    sport_data['是否有奖牌'] = sport_data['Medal'].apply(
        lambda x: 1 if x.strip() != '0' else 0  # 确保数据中没有多余的空格
    )

    # 按年份和国家分组，统计每年每个国家的奖牌数量
    sport_result = sport_data.groupby(['Year', 'NOC'])['是否有奖牌'].sum().reset_index()

    # 将结果存储到字典中
    results[sport] = sport_result

# 将所有结果保存到一个 Excel 文件
output_file = 'all_sports_medals_count.xlsx'
with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
    for sport, result in results.items():
        result.to_excel(writer, sheet_name=sport, index=False)

print(f"所有体育项目的奖牌统计结果已保存到 {output_file}")