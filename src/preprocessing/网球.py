import pandas as pd
import chardet

def detect_encoding(file_path):
    with open(file_path, 'rb') as f:
        result = chardet.detect(f.read())
        return result['encoding']

# 示例文件路径
file_path = '运动员的奖牌统计.csv'  # 替换为你的文件路径

# 检测文件编码
encoding = detect_encoding(file_path)
print(f"检测到文件编码为: {encoding}")

# 使用检测到的编码读取文件
df = pd.read_csv(file_path, encoding=encoding)

# 打印前几行内容
print(df.head())

# 统计网球项目奖牌数量
tennis_data = df[df['体育项目'] == 'Tennis']
tennis_data['是否有奖牌'] = tennis_data['是否有奖牌，若有奖牌则是什么奖牌类型(金银铜)'].apply(lambda x: 1 if x.strip() != '0' else 0)
result = tennis_data.groupby(['年份', '国家/地区奥委会'])['是否有奖牌'].sum().reset_index()

# 保存结果到Excel
output_file = 'tennis_medals_count.xlsx'
result.to_excel(output_file, index=False, engine='openpyxl')
print(f"结果已保存到 {output_file}")