# 1.12 Возможность изменить стилизацию вывода графиков - plt.style.use()

# список стилей - https://matplotlib.org/stable/gallery/style_sheets/style_sheets_reference.html
# print(plt.style.available)

import matplotlib.pyplot as plt
import pandas as pd

values = {'x1': [2, 4, 8, 12, 15, 20, 25],
          'x2': [1, 3, 7, 10, 13, 18, 22],
          'y1': [0, 5, 4, 11, 12, 10, 9],
          'y2': [3, 10, 15, 6, 5, 2, 1]}

df = pd.DataFrame(values)

plt.style.use('seaborn-v0_8')

plt.plot(df['x1'], df['y1'], df['x2'], df['y2'], linewidth=3, marker='o')
plt.legend(['x1_y1', 'x2_y2'])

plt.show()
