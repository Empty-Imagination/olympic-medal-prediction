import pandas as pd
import matplotlib.pyplot as plt

# 定义目标国家列表
target_countries = [
    "United States", "China", "Japan", "Australia", "France", "Netherlands", "Great Britain",
    "South Korea", "Italy", "Germany", "New Zealand", "Canada", "Uzbekistan", "Hungary",
    "Spain", "Sweden", "Kenya", "Norway", "Ireland", "Brazil", "Iran", "Ukraine",
    "Romania", "Georgia", "Belgium"
]

# 读取 Excel 文件
file_path = "filtered_Volleyball.xlsx"
df = pd.read_excel(file_path, engine='openpyxl')

# 筛选出目标国家的数据
filtered_df = df[df['NOC'].isin(target_countries)]

# 重命名列以便更清晰
filtered_df.rename(columns={'Year': 'Year', 'NOC': 'Country', '是否有奖牌': 'Medal Count'}, inplace=True)

# 按年份和国家分组，并计算每个年份的奖牌数总和
grouped_df = filtered_df.groupby(['Year', 'Country']).sum().reset_index()

# 按年份排序
grouped_df.sort_values(by='Year', inplace=True)

# 获取所有年份和国家的唯一值
years = grouped_df['Year'].unique()
countries = grouped_df['Country'].unique()

# 绘制折线图
plt.figure(figsize=(15, 8))

for country in countries:
    country_data = grouped_df[grouped_df['Country'] == country]
    plt.plot(country_data['Year'], country_data['Medal Count'], marker='o', label=country)

plt.title('Medal Count for Volleyball by Country and Year')
plt.xlabel('Year')
plt.ylabel('Medal Count')
plt.xticks(years, rotation=45)
plt.legend(loc='upper left', bbox_to_anchor=(1, 1))
plt.grid(True)

# 显示图表
plt.tight_layout()
plt.show()