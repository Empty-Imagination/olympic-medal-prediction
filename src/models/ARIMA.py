import pandas as pd
import numpy as np
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.stattools import adfuller
from sklearn.metrics import mean_squared_error, r2_score
from matplotlib import pyplot as plt


# 检查数据是否平稳
def check_stationarity(data, column, cutoff=0.05):
    test_result = adfuller(data[column].dropna())
    if test_result[1] < cutoff:
        print(f"The {column} data is stationary (ADF-statistic: {test_result[0]}, p-value: {test_result[1]})")
    else:
        print(f"The {column} data is non-stationary (ADF-statistic: {test_result[0]}, p-value: {test_result[1]})")


# 训练ARIMA模型
def train_arima(series, order=(1, 1, 1)):
    model = ARIMA(series, order=order)
    if len(series) >= 3:  # ARIMA模型需要至少3个数据点
        model_fit = model.fit()
    else:
        model_fit = None
    return model_fit


# ARIMA模型函数
def arima_forecast(data, order=(1, 1, 1), confidence=0.95, horizon=4):
    # 拟合ARIMA模型
    model_fit = train_arima(data, order)

    if model_fit is not None:
        # 预测
        forecast = model_fit.get_forecast(steps=horizon)
        pred_ci = forecast.conf_int(alpha=1 - confidence)

        # 计算预测精度
        actual = data[-10:].dropna()
        predicted = model_fit.fittedvalues[-10:].dropna()

        # 确保长度一致
        min_len = min(len(actual), len(predicted))
        actual = actual[-min_len:]
        predicted = predicted[-min_len:]

        if min_len >= 1:
            rmse = np.sqrt(mean_squared_error(actual, predicted))
            r2 = r2_score(actual, predicted)
        else:
            rmse = np.nan
            r2 = np.nan
    else:
        pred_ci = None
        rmse = np.nan
        r2 = np.nan

    return pred_ci, rmse, r2


# 主函数
def main():
    # 读取数据
    df = pd.read_csv('processed_medal_data.csv')

    # 打印列名
    print("DataFrame 列名：", df.columns.tolist())

    # 确保包含 'Year' 和 'Total' 列
    if 'Year' not in df.columns or 'Total' not in df.columns:
        raise ValueError("DataFrame 中缺少 'Year' 或 'Total' 列")

    # 转换年份为时间序列索引
    df['Year'] = pd.to_datetime(df['Year'], format='%Y')

    # 删除重复的年份数据
    df = df.drop_duplicates(subset=['Year'])

    df.set_index('Year', inplace=True)

    # 选择金牌和总奖牌数
    gold_medals = df['Total'].dropna()

    # 检查数据平稳性
    check_stationarity(df, 'Total')

    # 设置时间序列以年为单位
    gold_medals = gold_medals.asfreq('YS')

    # 设置ARIMA参数
    order = (1, 1, 1)  # 示例参数，你可以根据分析情况调整
    confidence = 0.95  # 置信区间

    # 预测到2028年
    forecast_horizon = 2028 - gold_medals.index[-1].year + 1  # 预测到2028年所需的步数
    pred_ci, rmse, r2 = arima_forecast(gold_medals, order, confidence, forecast_horizon)

    # 输出结果
    if pred_ci is not None:
        print(f"预测区间（{int(confidence * 100)}% 置信度）: [{pred_ci.iloc[-1, 0]}, {pred_ci.iloc[-1, 1]}]")
    else:
        print("无法生成预测区间，数据不足")

    print(f"RMSE: {rmse:.2f}, R²: {r2:.2f}")

    # 绘制预测图
    plt.figure(figsize=(10, 6))
    plt.plot(gold_medals, label='Historical Data')
    if pred_ci is not None:
        plt.fill_between(pred_ci.index, pred_ci.iloc[:, 0], pred_ci.iloc[:, 1], color='pink', alpha=0.3)
    plt.title('2028 Olympic Medal Forecast')
    plt.xlabel('Year')
    plt.ylabel('Total Medals')
    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()