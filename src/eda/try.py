import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
from matplotlib.font_manager import FontProperties
from scipy import stats
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# 使用 seaborn-v0_8 样式
plt.style.use('seaborn-v0_8')

# 设置中文字体（Windows 优先 SimHei，其他系统使用默认字体）
try:
    font = FontProperties(fname=r"C:\Windows\Fonts\SimHei.ttf") if os.name == "nt" else FontProperties()
except Exception:
    print("未找到中文字体，使用系统默认字体")
    font = FontProperties()

# 读取数据
try:
    # 尝试使用不同的编码方式读取CSV文件，并处理BOM标记
    medals = pd.read_csv('summerOly_medal_counts.csv', encoding='latin1')
    hosts = pd.read_csv('summerOly_hosts.csv', encoding='latin1')
    programs = pd.read_csv('summerOly_programs.csv', encoding='latin1')
    athletes = pd.read_csv('summerOly_athletes.csv', encoding='latin1')
except UnicodeDecodeError:
    medals = pd.read_csv('summerOly_medal_counts.csv', encoding='gbk')
    hosts = pd.read_csv('summerOly_hosts.csv', encoding='gbk')
    programs = pd.read_csv('summerOly_programs.csv', encoding='gbk')
    athletes = pd.read_csv('summerOly_athletes.csv', encoding='gbk')

# 清理列名中的BOM标记
hosts.columns = hosts.columns.str.replace('ï»¿', '')
medals.columns = medals.columns.str.replace('ï»¿', '')
programs.columns = programs.columns.str.replace('ï»¿', '')
athletes.columns = athletes.columns.str.replace('ï»¿', '')

# 打印数据结构信息
print("=== Data Structure Info ===")
print("\nMedals columns:", medals.columns.tolist())
print("\nHosts columns:", hosts.columns.tolist())
print("\nPrograms columns:", programs.columns.tolist())
print("\nAthletes columns:", athletes.columns.tolist())

# 1. 奖牌高级分析
def analyze_medals_advanced():
    plt.figure(figsize=(15, 12))

    # 1.1 历史奖牌分布
    plt.subplot(2, 2, 1)
    top_countries = medals.groupby('NOC')['Total'].sum().sort_values(ascending=False).head(10)
    sns.barplot(x=top_countries.index, y=top_countries.values)
    plt.title('Top 10 Countries by Total Medals')
    plt.xticks(rotation=45)

    # 1.2 奖牌类型占比趋势
    plt.subplot(2, 2, 2)
    recent_medals = medals[medals['Year'] >= 2000]
    medal_ratios = recent_medals.groupby('Year')[['Gold', 'Silver', 'Bronze']].sum()
    medal_ratios_pct = medal_ratios.div(medal_ratios.sum(axis=1), axis=0)
    medal_ratios_pct.plot(kind='area', stacked=True)
    plt.title('Medal Distribution Trend (2000-Present)')
    plt.grid(True)

    # 1.3 奖牌获得率的统计分布
    plt.subplot(2, 2, 3)
    medal_rates = medals.groupby('NOC')['Total'].sum() / len(medals['Year'].unique())
    sns.histplot(medal_rates, kde=True)
    plt.title('Distribution of Medal Winning Rates')

    # 1.4 主办国优势分析
    plt.subplot(2, 2, 4)
    host_advantage = []

    # 打印hosts数据的前几行来检查结构
    print("\nHosts data preview:")
    print(hosts.head())

    for _, row in hosts.iterrows():
        # 检查列名是否存在
        host_cols = row.index.tolist()
        if 'year' in [col.lower() for col in host_cols]:
            year_col = [col for col in host_cols if col.lower() == 'year'][0]
            host_col = [col for col in host_cols if col.lower() == 'host'][0]

            year = row[year_col]
            host_country = row[host_col].split(',')[-1].strip()
            host_medals = medals[(medals['Year'] == year) &
                                 (medals['NOC'].str.contains(host_country))]['Total'].values
            if len(host_medals) > 0:
                host_advantage.append(host_medals[0])

    plt.boxplot([host_advantage,
                 medals[~medals['NOC'].isin(hosts['Host'])]['Total'].values],
                labels=['Host Countries', 'Non-Host Countries'])
    plt.title('Host Country Advantage Analysis')

    plt.tight_layout()
    plt.savefig('medals_advanced_analysis.png')
    plt.close()

# 2. 运动项目高级分析
def analyze_sports_advanced():
    plt.figure(figsize=(15, 12))

    # 2.1 运动项目多样性趋势
    plt.subplot(2, 2, 1)
    sport_diversity = athletes.groupby('Year')['Sport'].nunique()
    sns.regplot(x=sport_diversity.index, y=sport_diversity.values)
    plt.title('Sport Diversity Trend Over Time')

    # 2.2 性别参与度热图
    plt.subplot(2, 2, 2)
    gender_sport_pivot = pd.crosstab(athletes['Sport'], athletes['Sex'])
    sns.heatmap(gender_sport_pivot, cmap='YlOrRd', annot=True, fmt='d')
    plt.title('Gender Participation Heatmap by Sport')

    # 2.3 项目成功率分析
    plt.subplot(2, 2, 3)
    medal_rates = athletes[athletes['Medal'].notna()].groupby('Sport')['Medal'].count() / \
                  athletes.groupby('Sport').size()
    medal_rates.sort_values(ascending=False).head(10).plot(kind='bar')
    plt.title('Top 10 Sports by Medal Success Rate')
    plt.xticks(rotation=45)

    # 2.4 项目聚类分析
    plt.subplot(2, 2, 4)
    sport_features = pd.get_dummies(athletes[['Sport', 'Sex', 'Medal']])
    scaler = StandardScaler()
    pca = PCA(n_components=2)
    sport_pca = pca.fit_transform(scaler.fit_transform(sport_features))
    plt.scatter(sport_pca[:, 0], sport_pca[:, 1], alpha=0.5)
    plt.title('Sport Clustering Analysis (PCA)')

    plt.tight_layout()
    plt.savefig('sports_advanced_analysis.png')
    plt.close()

# 3. 主办城市高级分析
def analyze_hosts_advanced():
    plt.figure(figsize=(15, 10))

    # 3.1 主办国地理分布
    # 清理主办国数据中的特殊字符
    hosts['Host'] = hosts['Host'].str.replace('Â', '').str.strip()
    host_counts = hosts['Host'].str.split(',').str[-1].str.strip().value_counts()

    plt.subplot(2, 1, 1)
    plt.pie(host_counts.values, labels=host_counts.index, autopct='%1.1f%%')
    plt.title('Olympic Host Countries Distribution')

    # 3.2 主办城市经济影响分析
    plt.subplot(2, 1, 2)
    host_years = hosts['Year'].astype(int).values
    host_total_medals = []
    for year in host_years:
        total = medals[medals['Year'] == year]['Total'].sum()
        host_total_medals.append(total)

    plt.plot(host_years, host_total_medals, marker='o')
    plt.title('Total Medals Trend in Olympic Years')
    plt.xlabel('Year')
    plt.ylabel('Total Medals')

    plt.tight_layout()
    plt.savefig('hosts_advanced_analysis.png', bbox_inches='tight')  # 添加bbox_inches参数
    plt.close()

# 4. 运动员高级分析
def analyze_athletes_advanced():
    plt.figure(figsize=(15, 12))

    # 4.1 运动员参与度分析（替换原来的年龄分析，因为没有年龄数据）
    plt.subplot(2, 2, 1)
    medalists = athletes[athletes['Medal'].notna()]
    non_medalists = athletes[athletes['Medal'].isna()]
    years = sorted(athletes['Year'].unique())
    medalist_counts = [len(medalists[medalists['Year'] == year]) for year in years]
    non_medalist_counts = [len(non_medalists[non_medalists['Year'] == year]) for year in years]

    plt.plot(years, medalist_counts, label='Medalists', marker='o')
    plt.plot(years, non_medalist_counts, label='Non-medalists', marker='o')
    plt.title('Athlete Participation Trend: Medalists vs Non-medalists')
    plt.xlabel('Year')
    plt.ylabel('Number of Athletes')
    plt.legend()
    plt.xticks(rotation=45)

    # 4.2 性别比例随时间变化
    plt.subplot(2, 2, 2)
    gender_ratio = pd.crosstab(athletes['Year'], athletes['Sex'])
    gender_ratio_pct = gender_ratio.div(gender_ratio.sum(axis=1), axis=0)
    gender_ratio_pct.plot(kind='area', stacked=True)
    plt.title('Gender Ratio Evolution Over Time')

    # 4.3 多金运动员分析
    plt.subplot(2, 2, 3)
    gold_medalists = athletes[athletes['Medal'] == 'Gold']
    top_athletes = gold_medalists['Name'].value_counts().head(10)
    sns.barplot(x=top_athletes.values, y=top_athletes.index)
    plt.title('Top 10 Athletes by Gold Medals')

    # 4.4 运动员国籍多样性
    plt.subplot(2, 2, 4)
    noc_diversity = athletes.groupby('Year')['NOC'].nunique()
    sns.regplot(x=noc_diversity.index, y=noc_diversity.values)
    plt.title('Country Participation Diversity Trend')

    plt.tight_layout()
    plt.savefig('athletes_advanced_analysis.png', bbox_inches='tight')  # 添加bbox_inches参数
    plt.close()

# 执行所有分析
if __name__ == "__main__":
    analyze_medals_advanced()
    analyze_sports_advanced()
    analyze_hosts_advanced()
    analyze_athletes_advanced()

    # 输出统计报告
    print("=== Olympic Games Analysis Report ===")
    print("\nTotal Olympics analyzed:", len(hosts))
    print("Total athletes analyzed:", len(athletes))
    print("Number of sports:", len(athletes['Sport'].unique()))
    print("Participating countries:", len(athletes['NOC'].unique()))

    # 高级统计分析
    print("\nAdvanced Statistical Analysis:")
    print("Medal distribution normality test:",
          stats.normaltest(medals['Total'].values))
    print("Correlation between Gold and Total medals:",
          stats.pearsonr(medals['Gold'], medals['Total']))