import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from sklearn.model_selection import TimeSeriesSplit

# 加载数据
try:
    medal_counts = pd.read_csv("summerOly_medal_counts.csv")
    hosts = pd.read_csv("summerOly_hosts.csv")
    events = pd.read_csv("summerOly_programs.csv")
except FileNotFoundError:
    print("文件未找到，请检查文件路径和文件名。")
    exit()
except pd.errors.EmptyDataError:
    print("数据文件为空，请检查数据文件。")
    exit()
except pd.errors.ParserError:
    print("数据文件格式错误，请检查数据文件格式。")
    exit()

# 合并数据并统一国家名称（示例）
def unify_country_names(df):
    df['Country'] = df['Country'].replace({
        'Soviet Union': 'Russia',
        'East Germany': 'Germany',
        'West Germany': 'Germany'
    })
    return df

medal_counts = unify_country_names(medal_counts)

# 生成时间序列特征
def create_features(df):
    # 滑动窗口统计（过去3届均值）
    df['Gold_MA3'] = df.groupby('Country')['Gold'].transform(lambda x: x.rolling(3, min_periods=1).mean())
    df['Total_MA3'] = df.groupby('Country')['Total'].transform(lambda x: x.rolling(3, min_periods=1).mean())

    # 是否为东道主
    df = df.merge(hosts[['Year', 'Host']], on='Year', how='left')
    df['Is_Host'] = (df['Country'] == df['Host']).astype(int)

    return df

medal_features = create_features(medal_counts)

# 标准化
scaler = MinMaxScaler()
try:
    scaled_features = scaler.fit_transform(medal_features[['Gold_MA3', 'Total_MA3', 'Is_Host']])
except ValueError as e:
    print(f"标准化出错：{e}")
    exit()

# 构建时序样本
def build_sequences(data, n_steps=3):
    X, y_gold, y_total = [], [], []
    countries = data['Country'].unique()
    for country in countries:
        country_data = data[data['Country'] == country].sort_values('Year')
        if len(country_data) < n_steps:
            continue  # 跳过数据不足的国家
        for i in range(n_steps, len(country_data)):
            X.append(scaled_features[i - n_steps:i])
            y_gold.append(country_data.iloc[i]['Gold'])
            y_total.append(country_data.iloc[i]['Total'])
    return np.array(X), np.array(y_gold), np.array(y_total)

X, y_gold, y_total = build_sequences(medal_features, n_steps=3)