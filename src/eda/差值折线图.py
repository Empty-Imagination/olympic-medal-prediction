import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 读取 Excel 文件（替换为你的文件路径）
df = pd.read_excel('111.xlsx')

# 假设你的数据中有 Country, Total, Gold 列，选择前25个国家
df_top25 = df.head(25)

# 提取需要的数据
countries = df_top25['Country']
total_values = df_top25['Total']
gold_values = df_top25['Gold']

# 创建一个新的图表
plt.figure(figsize=(10, 6))

# 绘制Total和Gold的折线图
plt.plot(countries, total_values, label='Total', marker='o', color='blue', linestyle='-', linewidth=2, markersize=6)
plt.plot(countries, gold_values, label='Gold', marker='o', color='red', linestyle='-', linewidth=2, markersize=6)  # Gold折线改为红色


# 添加y=0的虚线
plt.axhline(0, color='orange', linestyle='--', linewidth=1)

# 设置标题和标签
plt.title('Total and Gold per Country (Top 25)', fontsize=14)
plt.xlabel('Country', fontsize=12)
plt.ylabel('Value', fontsize=12)

# 设置x轴的旋转角度以便更好地显示国家名
plt.xticks(rotation=90)

# 美化图表（添加网格、图例等）
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()

# 调整布局以避免标签重叠
plt.tight_layout()

# 显示图表
plt.show()
