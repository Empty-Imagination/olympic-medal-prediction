import pandas as pd

# 读取CSV文件
file_name = "运动员的奖牌统计.xlsx"  # 请确保文件路径正确
df = pd.read_csv(file_name, delimiter=";")  # 假设CSV文件的列之间用分号分隔

# 数据预处理
# 确保列名符合预期
df.rename(columns={
    '姓名': 'Name',
    '性别': 'Gender',
    '运动队': 'Team',
    '国家/地区奥委会': 'NOC',
    '年份': 'Year',
    '城市': 'City',
    '体育项目': 'Sport',
    '项目小项': 'Event',
    '是否有奖牌，若有奖牌则是什么奖牌类型(金银铜)': 'Medal'
}, inplace=True)

# 按年份排序
df.sort_values(by='Year', inplace=True)

# 统计每个国家在每个项目中的奖牌数量
medal_count = df.pivot_table(index='NOC', columns='Event', values='Medal', aggfunc='count', fill_value=0)

# 保存结果到Excel文件
output_file = '奖牌统计.xlsx'
medal_count.to_excel(output_file)

print(f"奖牌统计结果已保存到文件：{output_file}")