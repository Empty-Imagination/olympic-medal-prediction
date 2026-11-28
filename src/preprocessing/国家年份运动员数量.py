import pandas as pd

# 读取CSV数据
df = pd.read_csv('summerOly_athletes.csv')

# 去除重复的运动员（同一国家、年份、姓名视为同一人）
df_unique = df.drop_duplicates(subset=['Year', 'NOC', 'Name'])

# 按年份、国家代码和国家名称分组统计人数
result = df_unique.groupby(['Year', 'NOC', 'Team']).size().reset_index(name='Participants')

# 按年份和国家代码排序
result_sorted = result.sort_values(by=['Year', 'NOC'])

# 保存到Excel文件（包含国家名称）
result_sorted.to_excel('olympic_participants_by_year_and_country.xlsx', index=False)

print("Excel文件已生成：每个年份每个国家的运动员数目.xlsx")