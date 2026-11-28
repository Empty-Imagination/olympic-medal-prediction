import pandas as pd


# 读取CSV文件
def read_csv(file_path):
    data = []
    with open(file_path, 'r') as file:
        for line in file:
            data.append(line.strip().split(','))
    return data


# 补充参加奥运会的次数
def add_olympic_counts(data):
    country_counts = {}
    header = data[0]  # 获取表头
    header.append('参加奥林匹克的次数')  # 添加新列

    for row in data[1:]:  # 跳过表头
        country = row[1]  # 国家名称
        if country not in country_counts:
            country_counts[country] = 1
        else:
            country_counts[country] += 1
        row.append(str(country_counts[country]))  # 添加参赛次数

    return header, data[1:]


# 将结果写入新的CSV文件
def write_to_excel(header, data, output_file):
    df = pd.DataFrame(data, columns=header)
    df.to_excel(output_file, index=False)


# 主程序
if __name__ == '__main__':
    input_file = '国家的而金银铜奖牌数.csv'  # 输入文件路径
    output_file = '国家的而金银铜奖牌数_new.xlsx'  # 输出文件路径

    # 读取数据
    data = read_csv(input_file)

    # 补充参加奥运会的次数
    header, updated_data = add_olympic_counts(data)

    # 写入Excel文件
    write_to_excel(header, updated_data, output_file)