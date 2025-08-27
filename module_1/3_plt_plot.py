# Строим первый график

import matplotlib.pyplot as plt
import pandas as pd

# Для отображения данных DataFrame
# from IPython.display import display
# display(df) или просто print(df)


values = [['Австралия', 25],
          ['Азия', 4540],
          ['Африка', 1280],
          ['Европа', 742],
          ['Северная Америка', 543],
          ['Южная Америка', 428]
          ]
columns = ['Часть света', 'Численность в 2018 г., млн чел.']
df = pd.DataFrame(values, columns=columns)

plt.plot(df['Часть света'], df['Численность в 2018 г., млн чел.'])
plt.show()

