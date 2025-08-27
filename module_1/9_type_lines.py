# 1.9 Ширина, цвет и типы линий графика

import matplotlib.pyplot as plt
import pandas as pd

values = {'x': [2, 4, 8, 12, 15, 20, 25], 'y': [0, 5, 4, 11, 12, 10, 9]}
df = pd.DataFrame(values)

# Ширина, цвет и типы линий графика
plt.plot(df['x'], df['y'], color='lime', linewidth=4, linestyle='-.', alpha=0.7)

# Сокращенные названия параметров
# plt.plot(df['x'], df['y'], c='lime', lw=4, ls='--')

plt.grid(color='grey', linestyle='--', linewidth=0.5)

plt.title('График зависимости признаков х и у', fontsize=14)

plt.xlabel(df.columns[0], fontsize=15)
plt.ylabel(df.columns[1], fontsize=15)

plt.show()
