import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# 加载数据
file_path = "按年份来的国家_new.xlsx"  # 替换为你的文件路径
data = pd.read_excel(file_path)

# 数据预处理
data['年份'] = pd.to_datetime(data['年份'], format='%Y')
data = data.sort_values('年份')

# 定义要预测的变量
variables = ['参加奥林匹克的次数', 'x4(派出的人数)', 'x5（新秀）', 'x6（老将）']

# 将字符串转换为数值，无法转换的设置为 NaN
data[variables] = data[variables].apply(pd.to_numeric, errors='coerce')

# 填充 NaN 值
data[variables] = data[variables].fillna(0)

# 特征工程
def create_features(data):
    features = data[['年份', '国家'] + variables]
    features['年份'] = features['年份'].dt.year
    return features

features = create_features(data)

# 模型训练
X = features.drop(['国家', '年份'], axis=1)
y = features[variables]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 模型评估
y_pred = model.predict(X_test)
print("Mean Squared Error:", mean_squared_error(y_test, y_pred))
print("R^2 Score:", r2_score(y_test, y_pred))

# 预测2028年数据
def predict_2028(model, data, variables):
    predictions = {}
    for country in data['国家'].unique():
        country_data = data[data['国家'] == country][['年份'] + variables]
        if len(country_data) < 3:
            predictions[country] = [0] * len(variables)
            continue
        latest_data = country_data.iloc[-1]
        latest_data['年份'] = 2028
        prediction = model.predict(latest_data[variables].values.reshape(1, -1))
        # 将预测结果四舍五入为最接近的整数
        rounded_prediction = np.round(prediction).astype(int)[0]
        # 确保非负
        rounded_prediction = np.maximum(rounded_prediction, 0)
        predictions[country] = [
            rounded_prediction[1],  # x4(派出的人数)
            rounded_prediction[2],  # x5（新秀）
            rounded_prediction[3]   # x6（老将）
        ]
    return predictions

predictions = predict_2028(model, data, variables)

# 确保预测结果包含所有国家
all_countries = pd.read_excel(file_path)['国家'].unique()
for country in all_countries:
    if country not in predictions:
        predictions[country] = [0, 0, 0]

# 将预测结果保存到Excel文件
output_file = "2028_预测结果_RandomForest.xlsx"
pd.DataFrame.from_dict(predictions, orient='index', columns=['参加的人数', '新秀人数', '老将人数']).to_excel(output_file)

print(f"预测结果已保存到 {output_file}")