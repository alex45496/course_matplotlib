# диаграмму с вертикальным расположением столбцов для данных по двум компаниям

import matplotlib.pyplot as plt
import pandas as pd

df_values = [['2019', 7238, 7239],
             ['2020', 7497, 7840],
             ['2021', 8997, 8410],
             ['2022', 9472, 9107]]
df_columns = ['Год',
              'Торговые площади Магнит, тыс. кв.м.',
              'Торговые площади X5Group, тыс. кв.м.'
              ]

df = pd.DataFrame(df_values, columns=df_columns)

plt.figure(figsize=(8, 6))

w = 0.1
x = df.index.values

plt.bar(x-w, df['Торговые площади Магнит, тыс. кв.м.'],
        width=w*2, color='red', alpha=0.5)

plt.bar(x+w, df['Торговые площади X5Group, тыс. кв.м.'],
        width=w*2, color='green', alpha=0.5)

plt.xticks(ticks=x, labels=df['Год'])

plt.legend(['Магнит', 'X5Group'])
plt.title('Торговые площади')
plt.xlabel('Год')
plt.ylabel('Торговые площади, тыс. кв.м.')

plt.show()