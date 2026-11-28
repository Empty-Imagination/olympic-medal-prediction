import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib as mpl

# ---------------------- 中文字体配置 ----------------------
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

# ---------------------- 数据加载预处理 ---------------------
def load_and_preprocess():
    data = pd.read_csv('processed_medal_data.csv')
    data['NOC'] = data['NOC'].str.strip()

    # 合并重复条目（如果有）
    grouped = data.groupby(['NOC', 'Year'])[['Gold', 'Silver', 'Bronze', 'Total']].sum()
    return grouped.reset_index()

# ---------------------- 可视化函数 -------------------------
def plot_grouped_heatmap(grouped_data, group_index, group_size, output_file):
    # 选择当前组的国家
    start = group_index * group_size
    end = (group_index + 1) * group_size if (group_index + 1) * group_size < len(grouped_data) else len(grouped_data)
    group_data = grouped_data.iloc[start:end]

    # 创建透视表（横向）
    pivot_table = group_data.pivot(columns='NOC', index='Year', values='Total')
    pivot_table = pivot_table.fillna(0)

    # 动态调整画布尺寸
    num_years = len(pivot_table)
    fig_width = max(24, num_years * 0.3)  # 每个年份分配0.3英寸宽度
    fig_height = max(12, len(pivot_table.columns) * 0.2)  # 每个国家分配0.2英寸高度
    plt.figure(figsize=(fig_width, fig_height))

    # 创建热力图
    ax = sns.heatmap(
        pivot_table,
        cmap='YlOrRd',
        annot=True,
        fmt='.0f',
        linewidths=0.1,  # 缩小线条宽度
        linecolor='white',
        cbar_kws={'label': 'Total Medals', 'shrink': 0.6},
        annot_kws={'size': 12, 'color': 'black'},  # 放大注解字体
        square=False
    )

    # 坐标轴优化
    plt.title(f'Olympic Medal Totals by Country (1896-2024) - Group {group_index + 1}',
              fontsize=16, pad=20, fontweight='bold')
    plt.xticks(rotation=45, ha='right', fontsize=12)  # 放大年份字体
    plt.yticks(fontsize=12)  # 放大国家代码字体

    # 输出优化
    plt.tight_layout()
    plt.savefig(output_file,
                dpi=300,
                bbox_inches='tight',
                pad_inches=0.1)
    plt.close()

# ---------------------- 执行主程序 -------------------------
if __name__ == "__main__":
    # 加载数据
    grouped_data = load_and_preprocess()

    # 计算每组的国家数量
    num_countries = len(grouped_data)
    group_size = num_countries // 4

    # 生成四张热力图
    for i in range(4):
        output_file = f'group_{i + 1}_medal_heatmap.png'
        plot_grouped_heatmap(grouped_data, i, group_size, output_file)

        print(f"""
        可视化结果已保存为 {output_file}
        由于包含部分国家数据，建议：
        1. 使用图片查看器打开(推荐IrfanView)
        2. 使用Ctrl+鼠标滚轮缩放查看细节
        3. 搜索功能定位特定国家
        """)