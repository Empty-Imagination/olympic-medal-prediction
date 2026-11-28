import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 验证对齐后的数据集
data = {
    '国家': ['United States', 'China', 'Japan', 'Australia', 'France', 'Netherlands',
             'GreatBritain', 'SouthKorea', 'Italy', 'Germany', 'NewZealand', 'Canada',
             'Uzbekistan', 'Hungary', 'Spain', 'Sweden', 'Kenya', 'Norway', 'Ireland',
             'Brazil', 'Iran', 'Ukraine', 'Romania', 'Georgia', 'Belgium', 'Bulgaria',
             'Serbia', 'CzechRepublic', 'Denmark', 'Azerbaijan', 'Croatia', 'Cuba',
             'Bahrain', 'Slovenia', 'ChineseTaipei', 'Austria', 'HongKong', 'Philippines',
             'Algeria', 'Indonesia', 'Israel', 'Poland', 'Kazakhstan', 'Jamaica',
             'SouthAfrica', 'Thailand', 'Ethiopia', 'Switzerland', 'Ecuador', 'Portugal',
             'Greece', 'Argentina', 'Egypt', 'Tunisia', 'Botswana', 'Chile', 'SaintLucia',
             'Uganda', 'DominicanRepublic', 'Guatemala', 'Morocco', 'Dominica', 'Pakistan',
             'Turkey', 'Mexico', 'Armenia', 'Colombia', 'Kyrgyzstan', 'NorthKorea',
             'Lithuania', 'India', 'Moldova', 'Kosovo', 'Cyprus', 'Fiji', 'Jordan',
             'Mongolia', 'Panama', 'Tajikistan', 'Albania', 'Grenada', 'Malaysia',
             'PuertoRico', 'CaboVerde', 'IvoryCoast', 'Peru', 'Qatar', 'RefugeeOlympicTeam',
             'Singapore', 'Slovakia', 'Zambia'],  # 91项

    '2028奖牌榜总计': [138, 86, 47, 49.973, 52.245, 40.745, 59, 34, 43, 36.749, 18, 25,
                       14, 23, 23, 11, 10, 6, 7, 26, 15, 10, 10, 9, 7, 6, 6, 6, 12, 8, 8,
                       10.153, 3, 5, 5, 8, 6, 3, 4, 4, 9, 11, 4, 8, 7, 4, 2, 9, 5, 2, 11,
                       4, 6, 5, 5, 4, 3, 4, 5, 3, 4, 2, 3, 7, 4, 5, 6, 4, 7, 3, 8, 4, 1,
                       0, 1, 1, 3, 2, 4, 1, 1, 2, 1, 3, 0, 0, 0, 2, 0, 0, 0],  # 末尾补充1个0 → 91项

    '金牌2028': [39, 42, 24, 19, 17, 14, 16, 15, 11, 12, 8, 8, 8, 5, 6, 5, 3, 4, 4, 4,
                 4, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 2, 2, 2, 2, 3, 1, 2, 3, 3, 2, 0, 1, 1,
                 2, 1, 1, 1, 1, 2, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0,
                 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]  # 91项
}

# 数据长度验证
assert len(data['国家']) == len(data['2028奖牌榜总计']) == len(data['金牌2028']), "数据列长度不一致！"

df = pd.DataFrame(data)

# 数据预处理：按金牌数降序排列，取前25名
df_sorted = df.sort_values(by='金牌2028', ascending=False).reset_index(drop=True)
top_countries = df_sorted.head(25)

# 设置绘图参数
plt.figure(figsize=(16, 12), dpi=120)
plt.rcParams['font.family'] = 'DejaVu Sans'
y_pos = np.arange(len(top_countries))
bar_width = 0.45

# 绘制双柱状图
gold_bars = plt.barh(y_pos - bar_width / 2,
                     top_countries['金牌2028'],
                     height=bar_width,
                     color='#FFD700',
                     edgecolor='black',
                     label='Gold Medals')

total_bars = plt.barh(y_pos + bar_width / 2,
                      top_countries['2028奖牌榜总计'],
                      height=bar_width,
                      color='#FF0000',  # 改为红色
                      edgecolor='black',
                      label='Total Medals')

# 添加数值标签函数
def add_value_labels(bars):
    for bar in bars:
        width = bar.get_width()
        plt.text(width + 0.8,
                 bar.get_y() + bar.get_height() / 2,
                 f'{width:.1f}',
                 va='center',
                 ha='left',
                 fontsize=9,
                 fontweight='bold')

add_value_labels(gold_bars)
add_value_labels(total_bars)

# 优化图表显示
plt.yticks(y_pos, top_countries['国家'], fontsize=10)
plt.gca().invert_yaxis()
plt.xlabel('Medal Count', fontsize=12, labelpad=10)
plt.title('2028 Olympic Games Prediction\nGold Medals vs Total Medals (Top 25 Countries)',
          fontsize=14, pad=20, fontweight='bold')
plt.legend(loc='upper right', fontsize=10)  # 图例位置改为右上角

# 添加辅助元素
plt.grid(axis='x', linestyle='--', alpha=0.6)
plt.xlim(0, max(top_countries['2028奖牌榜总计']) * 1.15)
plt.tight_layout()

plt.show()