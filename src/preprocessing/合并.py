import pandas as pd

# 读取第一个文件（奖牌数据）
df_medals = pd.read_excel("国家总奖牌数.xlsx", sheet_name="Sheet1")

# 读取第二个文件（参与与主办数据）
df_participation = pd.read_excel("olympic_participation_hosting.xlsx", sheet_name="Sheet1")

# 预处理：统一国家名称格式（去除空格）
df_medals["国家"] = df_medals["国家"].str.replace(" ", "")
df_participation["NOC"] = df_participation["NOC"].str.replace(" ", "")

# 对第二个文件按国家分组聚合（求和）
df_participation_agg = df_participation.groupby("NOC").agg({
    "Participations": "sum",
    "HostTimes": "sum"
}).reset_index()

# 合并数据（左连接，以奖牌数据为基础）
merged_df = pd.merge(
    df_medals,
    df_participation_agg,
    left_on="国家",
    right_on="NOC",
    how="left"
).drop(columns=["NOC"])  # 删除重复列

# 保存结果
merged_df.to_excel("merged_olympic_data.xlsx", index=False)