import pandas as pd

# 读取第一个Excel文件（国家运动员总数统计）
file1 = '国家运动员总数统计.xlsx'
df1 = pd.read_excel(file1)

# 读取第二个Excel文件（合并后的奥运数据）
file2 = 'merged_olympic_data.xlsx'
df2 = pd.read_excel(file2)

# 重命名第一个文件中的列，以便合并
df1 = df1.rename(columns={'Country': '国家', 'NOC': 'NOC', 'Total_Athletes': '总运动员数'})

# 合并两个DataFrame，基于'国家'列
merged_df = pd.merge(df2, df1, on='国家', how='left')

# 保存合并后的数据到新的Excel文件
output_file = 'merged_olympic_data_with_athletes.xlsx'
merged_df.to_excel(output_file, index=False)

print(f"合并后的数据已保存到文件 '{output_file}'")