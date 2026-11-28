import pandas as pd

# 读取原始数据
df = pd.read_csv('summerOly_athletes.csv')

# 去重处理（确保每个运动员在每届奥运会中只计一次）
df_unique = df.drop_duplicates(subset=['Year', 'NOC', 'Name'])

# 按国家代码(NOC)分组处理
result = []

for noc, group in df_unique.groupby('NOC'):
    # 获取按时间排序的年份列表
    years = sorted(group['Year'].unique())

    # 存储每年的参赛选手集合
    athletes_dict = {year: set(group[group['Year'] == year]['Name']) for year in years}

    # 遍历每个年份计算新旧选手
    for i, year in enumerate(years):
        # 获取当前年份的官方队伍名称（取首次出现的名称）
        team = group[group['Year'] == year]['Team'].iloc[0]

        if i == 0:  # 最早年份没有前届数据
            new = len(athletes_dict[year])
            old = 0
        else:
            # 获取前届选手集合
            prev_year = years[i - 1]
            prev_athletes = athletes_dict[prev_year]

            # 计算重叠选手（老选手）
            old = len(athletes_dict[year] & prev_athletes)
            new = len(athletes_dict[year]) - old

        # 记录结果
        result.append({
            'Year': year,
            'NOC': noc,
            'Team': team,
            'New_Participants': new,
            'Old_Participants': old
        })

# 创建结果DataFrame
result_df = pd.DataFrame(result)

# 按年份和国家排序
result_df = result_df.sort_values(by=['Year', 'NOC'])

# 保存到Excel文件
result_df.to_excel('选手参赛经验情况.xlsx', index=False)

print("处理完成！结果已保存至 选手参赛经验情况.xlsx")