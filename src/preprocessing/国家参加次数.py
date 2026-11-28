import pandas as pd
from collections import defaultdict

# 读取数据
medal_df = pd.read_csv("processed_medal_data.csv")
host_df = pd.read_csv("summerOly_hosts.csv")

# 处理参赛次数
# 每个国家每年只算一次参赛
participations = medal_df.groupby(['NOC', 'Year']).size().reset_index()
country_participations = participations.groupby('NOC').size().reset_index(name='Participations')

# 处理主办次数
# 提取国家名称并清理数据
def extract_country(host_str):
    return host_str.split(',')[-1].replace(' ', '').strip()

host_df['HostCountry'] = host_df['Host'].apply(extract_country)
host_counts = host_df['HostCountry'].value_counts().reset_index()
host_counts.columns = ['HostCountry', 'HostTimes']

# 创建国家名称映射表（处理不同名称表示）
country_mapping = {
    'United Kingdom': 'Great Britain',
    'Soviet Union': 'Russia',  # 根据历史情况处理
    'West Germany': 'Germany',
    'Unified Team': 'Russia',
    'ROC': 'Russia'
}

# 合并数据
final_df = pd.merge(
    country_participations,
    host_counts,
    left_on='NOC',
    right_on='HostCountry',
    how='left'
).drop('HostCountry', axis=1).fillna(0)

# 处理国家名称映射
final_df['NOC'] = final_df['NOC'].replace(country_mapping)
final_df = final_df.groupby('NOC').agg({
    'Participations': 'sum',
    'HostTimes': 'sum'
}).reset_index()

# 输出到Excel
final_df.to_excel("olympic_participation_hosting.xlsx", index=False)

print("处理完成，结果已保存到 olympic_participation_hosting.xlsx")