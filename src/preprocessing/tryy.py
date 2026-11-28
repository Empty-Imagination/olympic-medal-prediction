import pandas as pd

# 定义要保留的国家名称和对应的NOC代码
country_mapping = {
    "United States": "USA",
    "China": "CHN",
    "Japan": "JPN",
    "Australia": "AUS",
    "France": "FRA",
    "Netherlands": "NED",
    "Great Britain": "GBR",
    "South Korea": "KOR",
    "Italy": "ITA",
    "Germany": "GER",
    "New Zealand": "NZL",
    "Canada": "CAN",
    "Uzbekistan": "UZB",
    "Hungary": "HUN",
    "Spain": "ESP",
    "Sweden": "SWE",
    "Kenya": "KEN",
    "Norway": "NOR",
    "Ireland": "IRL",
    "Brazil": "BRA",
    "Iran": "IRI",
    "Ukraine": "UKR",
    "Romania": "ROU",
    "Georgia": "GEO",
    "Belgium": "BEL"
}

# 输入和输出文件路径
input_file = "Volleyball.xlsx"  # 替换为你的输入文件路径
output_file = ("filtered_Volleyball.xlsx")  # 替换为你的输出文件路径

# 读取Excel文件
df = pd.read_excel(input_file)

# 将NOC代码替换为国家名称
df["NOC"] = df["NOC"].replace({v: k for k, v in country_mapping.items()})

# 只保留指定国家的数据
filtered_df = df[df["NOC"].isin(country_mapping.keys())]

# 保存结果到新的Excel文件
filtered_df.to_excel(output_file, index=False)

print(f"处理完成，结果已保存到 {output_file}")