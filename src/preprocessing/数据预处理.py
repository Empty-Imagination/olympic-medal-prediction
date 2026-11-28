# -*- coding: utf-8 -*-
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib import font_manager
import warnings

warnings.filterwarnings('ignore')

# ---------------------- 字体配置 ----------------------
# 自动查找可用中文字体
try:
    font_path = [f.name for f in font_manager.fontManager.ttflist if 'SimHei' in f.name][0]
    plt.rcParams['font.family'] = 'SimHei'
except:
    print("警告：未找到系统默认中文字体，图表可能显示乱码")

plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题


# ---------------------- 数据加载 ----------------------
def load_data(file_path):
    """加载并预处理数据"""
    try:
        data = pd.read_csv(file_path)
        data['NOC'] = data['NOC'].str.strip()
        return data.groupby(['NOC', 'Year'])[['Gold', 'Silver', 'Bronze', 'Total']].sum().reset_index()
    except Exception as e:
        print(f"数据加载失败: {str(e)}")
        return None


# ---------------------- 可视化函数 ----------------------
def plot_country_medal_trend(grouped_data, noc_code):
    """单个国家奖牌趋势图"""
    try:
        country_data = grouped_data[grouped_data['NOC'] == noc_code]
        if country_data.empty:
            raise ValueError(f"未找到国家代码 {noc_code} 的数据")

        plt.figure(figsize=(12, 6))
        plt.plot(country_data['Year'], country_data['Gold'], label='金牌', marker='o', color='#FFD700', linewidth=2)
        plt.plot(country_data['Year'], country_data['Silver'], label='银牌', marker='o', color='#C0C0C0', linewidth=2)
        plt.plot(country_data['Year'], country_data['Bronze'], label='铜牌', marker='o', color='#CD7F32', linewidth=2)
        plt.plot(country_data['Year'], country_data['Total'], label='总数', marker='o', linestyle='--', color='#2E86C1',
                 linewidth=2)

        plt.title(f'{noc_code} 历届奥运会奖牌趋势', fontsize=14, fontweight='bold')
        plt.xlabel('年份', fontsize=12)
        plt.ylabel('奖牌数量', fontsize=12)
        plt.legend(title='奖牌类型', title_fontsize=12)
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
        plt.close()

    except Exception as e:
        print(f"生成趋势图时出错: {str(e)}")


def plot_medal_distribution(grouped_data, noc_code):
    """奖牌分布堆叠柱状图"""
    try:
        country_data = grouped_data[grouped_data['NOC'] == noc_code]
        if country_data.empty:
            raise ValueError(f"未找到国家代码 {noc_code} 的数据")

        plt.figure(figsize=(12, 6))
        plt.bar(country_data['Year'], country_data['Gold'], label='金牌', color='#FFD700')
        plt.bar(country_data['Year'], country_data['Silver'], bottom=country_data['Gold'],
                label='银牌', color='#C0C0C0')
        plt.bar(country_data['Year'], country_data['Bronze'],
                bottom=country_data['Gold'] + country_data['Silver'],
                label='铜牌', color='#CD7F32')

        plt.title(f'{noc_code} 奖牌分布', fontsize=14, fontweight='bold')
        plt.xlabel('年份', fontsize=12)
        plt.ylabel('奖牌数量', fontsize=12)
        plt.legend(title='奖牌类型', title_fontsize=12)
        plt.xticks(rotation=45)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.tight_layout()
        plt.show()
        plt.close()

    except Exception as e:
        print(f"生成分布图时出错: {str(e)}")


def generate_top_countries_plots(grouped_data, top_n=20):
    """生成前N个国家的分析图表"""
    try:
        # 获取总奖牌数前20的国家
        total_medals = grouped_data.groupby('NOC')['Total'].sum().sort_values(ascending=False)
        top_countries = total_medals.head(top_n).index.tolist()

        print(f"正在生成前{top_n}个国家的图表...")

        for country in top_countries:
            print(f"\n生成 {country} 的图表:")
            plot_country_medal_trend(grouped_data, country)
            plot_medal_distribution(grouped_data, country)

        print("\n所有图表生成完成！")

    except Exception as e:
        print(f"生成图表时出错: {str(e)}")


# ---------------------- 主程序 ----------------------
if __name__ == "__main__":
    # 加载数据
    grouped_data = load_data('processed_medal_data.csv')
    if grouped_data is not None:
        generate_top_countries_plots(grouped_data, top_n=20)