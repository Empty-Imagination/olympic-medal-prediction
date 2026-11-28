import numpy as np
import matplotlib.pyplot as plt

# 模拟数据
years = np.arange(1900, 2025, 10)
coach_effect = np.random.normal(0, 1, len(years))  # 教练效应
training_effect = np.random.normal(0, 1, len(years))  # 训练体系效应
infrastructure_effect = np.random.normal(0, 1, len(years))  # 基础设施效应

# 模拟奖牌数
medals = 10 + 5 * coach_effect + 3 * training_effect + 2 * infrastructure_effect

# 灵敏度分析
sensitivity_analysis = {
    'coach_effect': coach_effect,
    'training_effect': training_effect,
    'infrastructure_effect': infrastructure_effect,
    'medals': medals
}

# 绘图
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(years, sensitivity_analysis['coach_effect'], label='Coach Effect')
ax.plot(years, sensitivity_analysis['training_effect'], label='Training Effect')
ax.plot(years, sensitivity_analysis['infrastructure_effect'], label='Infrastructure Effect')
ax.plot(years, sensitivity_analysis['medals'], label='Medals', color='red')

ax.set_xlabel('Year')
ax.set_ylabel('Effect')
ax.set_title('Sensitivity Analysis')
ax.legend()
plt.grid(True)
plt.show()