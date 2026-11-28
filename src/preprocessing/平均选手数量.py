import pandas as pd

# 给定的 NOC 列表
nocs = [
    "AFG", "ALB", "ALG", "ARG", "ARM", "ANZ", "AUS", "AUT", "AZE", "BAH", "BRN", "BAR", "BLR", "BEL", "BER",
    "BOH", "BOT", "BRA", "BUL", "BDI", "CMR", "CAN", "CHI", "CHN", "COL", "CRO", "CUB", "CYP", "TCH", "DEN",
    "DJI", "DMA", "ECU", "EGY", "ERI", "EST", "ETH", "FIJ", "FIN", "FRA", "GAB", "GEO", "GER", "GHA", "GRE",
    "GRN", "GUA", "GUY", "HAI", "HUN", "ISL", "IND", "INA", "IRI", "IRQ", "IRL", "ISR", "ITA", "JAM", "JPN",
    "JOR", "KAZ", "KEN", "KOS", "KUW", "KGZ", "LAT", "LIB", "LTU", "LUX", "MKD", "MAS", "MRI", "MEX", "MDA",
    "MGL", "MNE", "MAR", "MOZ", "NAM", "NED", "NIG", "NGR", "NOR", "PAK", "PAN", "PAR", "PER", "PHI", "POL",
    "POR", "QAT", "ROU", "RUS", "SAM", "SEN", "SRB", "SGP", "SVK", "SLO", "ESP", "SUD", "SUR", "SWE", "SUI",
    "SYR", "TJK", "TAN", "THA", "TOG", "TGA", "TUN", "TUR", "TKM", "UGA", "UKR", "URU", "UZB", "VEN", "VIE",
    "YUG", "ZAM", "ZIM"
]

# 读取 Excel 文件
df = pd.read_excel('sorted_average_participants.xlsx', sheet_name='Sheet1')

# 过滤数据，只保留给定 NOC 列表中的国家
df_filtered = df[df['Country'].isin(nocs)].copy()

# 按照给定的 NOC 顺序排序
df_filtered['Country'] = pd.Categorical(df_filtered['Country'], categories=nocs, ordered=True)
df_sorted = df_filtered.sort_values('Country')

# 生成新的 Excel 文件
df_sorted.to_excel('filtered_sorted_average_participants.xlsx', index=False)

print("处理完成，已生成 filtered_sorted_average_participants.xlsx 文件")