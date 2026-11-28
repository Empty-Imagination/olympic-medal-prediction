import pandas as pd

# 读取原始数据
df = pd.read_excel('新.xlsx', sheet_name='Sheet1')

# 定义数值列并处理缺失值
numeric_cols = ['金牌数', '银牌数', '铜牌数', '总牌数', 'x1（参加奥运会次数）', 'x2(主办方)', '总运动员数']
df[numeric_cols] = df[numeric_cols].fillna(0).apply(pd.to_numeric, errors='coerce').fillna(0)
df['NOC'] = df['NOC'].fillna('')  # 清理NOC列空值

# 定义聚合规则
agg_rules = {
    'NOC': lambda x: x.loc[x != ''].iloc[0] if (x != '').any() else '',
    **{col: 'sum' for col in numeric_cols}
}

# 执行分组聚合
result = df.groupby('国家', as_index=False).agg(agg_rules)

# 后处理
result['NOC'] = result['NOC'].replace('', pd.NA)  # 标准化空值显示
result = result[['国家', 'NOC'] + numeric_cols]    # 保持列顺序

# 生成新Excel文件（自动覆盖同名文件）
output_path = "国家奥运数据_合并版.xlsx"
result.to_excel(output_path, index=False, engine='openpyxl')

print(f"新文件已生成：{output_path}")