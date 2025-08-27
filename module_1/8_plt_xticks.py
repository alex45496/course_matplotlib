# Функции plt.xticks() и plt.yticks() применяются в тех случаях,
# когда нам требуется принудительно установить свои значения на осях графика.

import matplotlib.pyplot as plt
import pandas as pd

values = {'x': [2, 4, 8, 12, 15, 20, 25], 'y': [0, 5, 4, 11, 12, 10, 9]}
df = pd.DataFrame(values)

plt.plot(df['x'], df['y'])
plt.grid(color='grey', linestyle='--', linewidth=0.5)
plt.title('График зависимости признаков х и у', fontsize=14)
plt.xlabel(df.columns[0], fontsize=14, color='red')
plt.ylabel(df.columns[1], fontsize=14, color='red')

# Принудительно установить свои значения на осях графика
plt.xticks(range(0, 26), rotation=45)
plt.yticks([0, 1, 2, 3, 4, 5, 10], rotation=45)

plt.show()
