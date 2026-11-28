import pandas as pd

# 国家列表
countries = [
    "Afghanistan", "Albania", "Algeria", "Argentina", "Armenia", "Australasia", "Australia", "Austria", "Azerbaijan",
    "Bahamas", "Bahrain", "Barbados", "Belarus", "Belgium", "Bermuda", "Bohemia", "Botswana", "Brazil", "BritishWestIndies",
    "Bulgaria", "BurkinaFaso", "Burundi", "CaboVerde", "Cameroon", "Canada", "Ceylon", "Chile", "China", "ChineseTaipei",
    "Colombia", "CostaRica", "Croatia", "Cuba", "Cyprus", "CzechRepublic", "Czechoslovakia", "Denmark", "Djibouti",
    "Dominica", "DominicanRepublic", "EastGermany", "Ecuador", "Egypt", "Eritrea", "Estonia", "Ethiopia", "FRYugoslavia",
    "Fiji", "Finland", "Formosa", "France", "Gabon", "Georgia", "Germany", "Ghana", "GreatBritain", "Greece", "Grenada",
    "Guatemala", "Guyana", "Haiti", "HongKong", "Hungary", "Iceland", "IndependentOlympicAthletes", "IndependentOlympicParticipants",
    "India", "Indonesia", "Iran", "Iraq", "Ireland", "Israel", "Italy", "IvoryCoast", "Jamaica", "Japan", "Jordan", "Kazakhstan",
    "Kenya", "Kosovo", "Kuwait", "Kyrgyzstan", "Latvia", "Lebanon", "Lithuania", "Luxembourg", "Macedonia", "Malaysia", "Mauritius",
    "Mexico", "Mixedteam", "Moldova", "Mongolia", "Montenegro", "Morocco", "Mozambique", "Namibia", "Netherlands", "NetherlandsAntilles",
    "NewZealand", "Niger", "Nigeria", "NorthKorea", "NorthMacedonia", "Norway", "Pakistan", "Panama", "Paraguay", "Peru", "Philippines",
    "Poland", "Portugal", "PuertoRico", "Qatar", "ROC", "RefugeeOlympicTeam", "Romania", "Russia", "RussianEmpire", "SaintLucia",
    "Samoa", "SanMarino", "SaudiArabia", "Senegal", "Serbia", "SerbiaandMontenegro", "Singapore", "Slovakia", "Slovenia", "SouthAfrica",
    "SouthKorea", "SovietUnion", "Spain", "SriLanka", "Sudan", "Suriname", "Sweden", "Switzerland", "Syria", "Taiwan", "Tajikistan",
    "Tanzania", "Thailand", "Togo", "Tonga", "TrinidadandTobago", "Tunisia", "Turkey", "Turkmenistan", "Uganda", "Ukraine", "UnifiedTeam",
    "UnitedArabEmirates", "UnitedStates", "UnitedTeamofGermany", "Uruguay", "Uzbekistan", "Venezuela", "Vietnam", "VirginIslands",
    "WestGermany", "Yugoslavia", "Zambia", "Zimbabwe"
]

# 地理位置编码
asia = ["Afghanistan", "Armenia", "Azerbaijan", "Bahrain", "China", "ChineseTaipei", "Cyprus", "Georgia", "HongKong", "India", "Indonesia", "Iran", "Iraq", "Israel", "Japan", "Jordan", "Kazakhstan", "Kuwait", "Kyrgyzstan", "Lebanon", "Malaysia", "Mongolia", "NorthKorea", "Oman", "Pakistan", "Philippines", "Qatar", "SaudiArabia", "Singapore", "SouthKorea", "SriLanka", "Syria", "Taiwan", "Tajikistan", "Thailand", "Turkmenistan", "UnitedArabEmirates", "Uzbekistan", "Vietnam", "Yemen", "Formosa"]
europe = ["Albania", "Andorra", "Austria", "Belarus", "Belgium", "Bosnia and Herzegovina", "Bulgaria", "Croatia", "CzechRepublic", "Czechoslovakia", "Denmark", "EastGermany", "Estonia", "Finland", "France", "Germany", "GreatBritain", "Greece", "Hungary", "Iceland", "Ireland", "Italy", "Latvia", "Lithuania", "Luxembourg", "Macedonia", "Malta", "Moldova", "Monaco", "Montenegro", "Netherlands", "Norway", "Poland", "Portugal", "Romania", "Russia", "SanMarino", "Serbia", "SerbiaandMontenegro", "Slovakia", "Slovenia", "Spain", "Sweden", "Switzerland", "Turkey", "Ukraine", "UnitedKingdom", "VaticanCity", "WestGermany", "Yugoslavia", "Bohemia", "FRYugoslavia", "ROC", "RussianEmpire", "UnifiedTeam", "UnitedTeamofGermany"]
africa = ["Algeria", "Angola", "Benin", "Botswana", "BurkinaFaso", "Burundi", "CaboVerde", "Cameroon", "Central African Republic", "Chad", "Comoros", "Congo", "Djibouti", "Egypt", "Equatorial Guinea", "Eritrea", "Ethiopia", "Gabon", "Gambia", "Ghana", "Guinea", "Guinea-Bissau", "IvoryCoast", "Kenya", "Lesotho", "Liberia", "Libya", "Madagascar", "Malawi", "Mali", "Mauritania", "Mauritius", "Morocco", "Mozambique", "Namibia", "Niger", "Nigeria", "Rwanda", "Sao Tome and Principe", "Senegal", "Seychelles", "Sierra Leone", "Somalia", "SouthAfrica", "South Sudan", "Sudan", "Swaziland", "Tanzania", "Togo", "Tunisia", "Uganda", "Zambia", "Zimbabwe"]
north_america = ["Antigua and Barbuda", "Bahamas", "Barbados", "Belize", "Canada", "Costa Rica", "Cuba", "Dominica", "Dominican Republic", "El Salvador", "Grenada", "Guatemala", "Haiti", "Honduras", "Jamaica", "Mexico", "Nicaragua", "Panama", "Saint Kitts and Nevis", "Saint Lucia", "Saint Vincent and the Grenadines", "Trinidad and Tobago", "United States", "BritishWestIndies", "NetherlandsAntilles", "PuertoRico", "VirginIslands"]
south_america = ["Argentina", "Bolivia", "Brazil", "Chile", "Colombia", "Ecuador", "Guyana", "Paraguay", "Peru", "Suriname", "Uruguay", "Venezuela"]
oceania = ["Australia", "Fiji", "Kiribati", "Marshall Islands", "Micronesia", "Nauru", "New Zealand", "Palau", "Papua New Guinea", "Samoa", "Solomon Islands", "Tonga", "Tuvalu", "Vanuatu", "Australasia"]

# 创建一个字典来存储国家及其对应的地理位置编码
country_code = {}

for country in countries:
    if country in asia:
        country_code[country] = 0
    elif country in europe:
        country_code[country] = 1
    elif country in africa:
        country_code[country] = 2
    elif country in north_america:
        country_code[country] = 3
    elif country in south_america:
        country_code[country] = 4
    elif country in oceania:
        country_code[country] = 5
    else:
        country_code[country] = -1  # 未知地理位置

# 将字典转换为DataFrame
df = pd.DataFrame(list(country_code.items()), columns=['Country', 'LocationCode'])

# 生成Excel文件
df.to_excel('country_location_codes.xlsx', index=False)

print("Excel文件已生成：country_location_codes.xlsx")