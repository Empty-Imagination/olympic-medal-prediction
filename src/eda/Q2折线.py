import matplotlib.pyplot as plt
import pandas as pd
from collections import defaultdict

# 读取Excel文件
excel_file = "中国和美国女排还有体操队.xlsx"
df = pd.read_excel(excel_file)

# 初始化数据结构
sports = ["排球", "体操"]  # 根据Excel中的实际值修改
teams = ["中国", "美国", "尼日利亚"]  # 根据Excel中的实际值修改
results = {sport: {team: defaultdict(int) for team in teams} for sport in sports}

# 处理数据
for index, row in df.iterrows():
    team = row["队伍"]  # 根据Excel中的实际列名修改
    sport = row["运动项目"]  # 根据Excel中的实际列名修改
    year = int(row["年份"])  # 确保Year是数值类型
    medal = str(row["奖牌"]).strip()  # 确保Medal是字符串类型

    if team in teams and sport in sports:
        if medal != "No medal":
            results[sport][team][year] += 1

# 绘制折线图
for sport in sports:
    plt.figure(figsize=(10, 5))
    for team in teams:
        years = sorted(results[sport][team].keys())
        medals = [results[sport][team][year] for year in years]
        if years and medals:
            plt.plot(years, medals, marker='o', label=f'{team} {sport}')
        else:
            print(f"No data for {team} in {sport}")
    plt.title(f'{sport} 奖牌数量变化')
    plt.xlabel('年份')
    plt.ylabel('奖牌数量')
    plt.legend()
    plt.grid(True)
    plt.show()