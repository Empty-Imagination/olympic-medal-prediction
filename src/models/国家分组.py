import pandas as pd
import numpy as np
import statsmodels.api as sm
from scipy import stats

# 数据预处理
df = pd.read_csv('processed_medal_data.csv')
df['NOC'] = df['NOC'].str.strip()  # 清理国家名称空格
df = df[df['Year'] <= 2024]  # 使用所有历史数据建模

# 国家分类（基于历史总奖牌数）
country_medals = df.groupby('NOC')['Total'].sum()
thresholds = country_medals.quantile([0.75, 0.25])
categories = pd.cut(country_medals,
                    bins=[-1, thresholds[0.25], thresholds[0.75], float('inf')],
                    labels=['不发达体育国家', '中等体育建设国家', '体育大国'])


# 预测模型函数
def predict_medals(noc):
    """基于线性回归的奖牌预测函数"""
    data = df[df['NOC'] == noc].sort_values('Year')
    if len(data) < 2:  # 不足两年数据无法建模
        return {'Gold': (0, 0, 0), 'Total': (0, 0, 0)}

    # 确保输入为二维数组
    X = sm.add_constant(data[['Year']])  # 使用双括号保持二维结构
    results = {}

    # 金牌预测
    try:
        model_gold = sm.OLS(data['Gold'], X).fit()
        pred_X = sm.add_constant([[2028]])  # 二维预测输入
        pred_gold = model_gold.get_prediction(pred_X).summary_frame()
        gold_pred = (pred_gold['mean'][0], pred_gold['obs_ci_lower'][0], pred_gold['obs_ci_upper'][0])
    except:
        gold_pred = (0, 0, 0)

    # 总奖牌预测
    try:
        model_total = sm.OLS(data['Total'], X).fit()
        pred_total = model_total.get_prediction(pred_X).summary_frame()
        total_pred = (pred_total['mean'][0], pred_total['obs_ci_lower'][0], pred_total['obs_ci_upper'][0])
    except:
        total_pred = (0, 0, 0)

    return {'Gold': gold_pred, 'Total': total_pred}


# 生成预测结果
predictions = []
for noc in df['NOC'].unique():
    pred = predict_medals(noc)
    predictions.append({
        'NOC': noc,
        '分类': categories.get(noc, '不发达体育国家'),
        '预测金牌': pred['Gold'][0],
        '金牌区间': f"{pred['Gold'][1]:.1f}-{pred['Gold'][2]:.1f}",
        '预测总奖牌': pred['Total'][0],
        '总奖牌区间': f"{pred['Total'][1]:.1f}-{pred['Total'][2]:.1f}"
    })

pred_df = pd.DataFrame(predictions)

# 模型评估（使用2020年数据验证）
train = df[df['Year'] < 2020]
test = df[df['Year'] == 2020]
maes = []
for noc in test['NOC'].unique():
    if noc not in train['NOC'].unique(): continue
    train_data = train[train['NOC'] == noc]
    if len(train_data) < 2: continue

    X_train = sm.add_constant(train_data[['Year']])
    model = sm.OLS(train_data['Total'], X_train).fit()

    try:
        pred = model.predict(sm.add_constant([[2020]]))
        true_value = test[test['NOC'] == noc]['Total'].values[0]
        mae = np.abs(pred[0] - true_value)
        maes.append(mae)
    except:
        continue

mean_mae = np.mean(maes) if maes else 0
print(f"模型平均绝对误差（MAE）: {mean_mae:.1f} 枚")

# 首次获奖牌国家预测
no_medal_countries = [noc for noc in df['NOC'].unique() if df[df['NOC'] == noc]['Total'].sum() == 0]
new_winners = pred_df[
    (pred_df['NOC'].isin(no_medal_countries)) &
    (pred_df['预测总奖牌'] > 0.5)
    ]
prob = len(new_winners) / len(no_medal_countries) if no_medal_countries else 0

# 结果分析
top_countries = pred_df.sort_values('预测总奖牌', ascending=False).head(10)
progress_mask = pred_df['预测总奖牌'] > (pred_df['预测总奖牌'] +
                                         (pred_df['总奖牌区间'].apply(
                                             lambda x: float(x.split('-')[1]) - float(x.split('-')[0])) / 2))
decline_mask = pred_df['预测总奖牌'] < (pred_df['预测总奖牌'] -
                                        (pred_df['总奖牌区间'].apply(
                                            lambda x: float(x.split('-')[1]) - float(x.split('-')[0])) / 2))

print("\n2028预测奖牌榜前10:")
print(top_countries[['NOC', '分类', '预测总奖牌', '总奖牌区间']].to_string(index=False))
print("\n最可能进步的国家:", pred_df[progress_mask]['NOC'].head(5).tolist())
print("可能退步的国家:", pred_df[decline_mask]['NOC'].head(5).tolist())
print(f"\n预计首次获奖牌国家数量: {len(new_winners)}个，概率: {prob:.1%}")

# 结果保存
pred_df.to_csv('olympic_predictions_2028.csv', index=False)