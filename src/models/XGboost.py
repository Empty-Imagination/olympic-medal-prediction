import pandas as pd
import numpy as np
import xgboost as xgb
from sklearn.model_selection import TimeSeriesSplit
from sklearn.metrics import mean_squared_error
import os

# 加载数据
file_path = "副本国家的而金银铜奖牌数_new.xlsx"  # 替换为你的文件路径
data = pd.read_excel(file_path)

# 数据预处理
data['年份'] = pd.to_datetime(data['年份'], format='%Y')
data = data.sort_values('年份')

# 定义要预测的变量
variables = ['x1(主办方)', 'x2（地理位置）', '参加奥林匹克的次数', 'x4(派出的人数)', 'x5（新秀）', 'x6（老将）']

# 将字符串转换为数值，无法转换的设置为 NaN
data[variables] = data[variables].apply(pd.to_numeric, errors='coerce')

# 填充 NaN 值
data[variables] = data[variables].fillna(0)

# 创建时间序列数据
def create_time_series(data, variables):
    time_series = data.groupby(['年份', '国家'])[variables].sum().unstack()
    return time_series

time_series = create_time_series(data, variables)

# 定义特征和目标
def create_features(data, target):
    features = []
    for i in range(1, 11):
        data[f'lag_{i}'] = data[target].shift(i)
    return data.dropna()

# 预测2028年数据
predictions = {}
for country in time_series.columns:
    country_data = time_series[country].dropna()
    if len(country_data) < 3:
        predictions[country] = [0] * len(variables)
        continue
    model = xgb.XGBRegressor(n_estimators=100, max_depth=3, learning_rate=0.1, objective='reg:squarederror')
    model.fit(country_data[:-1], country_data[1:])
    forecast = model.predict(country_data[-1].reshape(1, -1))
    forecast = np.maximum(forecast, 0)  # 确保非负
    predictions[country] = forecast

# 确保预测结果包含2024年参加奥运会的所有206个国家
all_countries = pd.read_excel(file_path)['国家'].unique()
for country in all_countries:
    if country not in predictions:
        predictions[country] = [0] * len(variables)

# 将预测结果保存到Excel文件
output_file = "2028_预测结果_XGBoost.xlsx"
pd.DataFrame.from_dict(predictions, orient='index', columns=variables).to_excel(output_file)

print(f"预测结果已保存到 {output_file}")